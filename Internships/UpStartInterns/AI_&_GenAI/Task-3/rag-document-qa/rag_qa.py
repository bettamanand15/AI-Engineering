import os
import numpy as np
from sentence_transformers import SentenceTransformer


def prepare_sample_docs(folder="docs"):
    os.makedirs(folder, exist_ok=True)
    files = {
        "leave_policy.txt": (
            "Employees get 18 paid annual leaves per calendar year. "
            "Unused leaves up to 5 days can be carried forward to the next year. "
            "Sick leave requires a medical certificate if the absence is more than 2 consecutive days. "
            "Work from home is allowed 2 days per week with manager approval."
        ),
        "expense_rules.txt": (
            "Travel reimbursement claims must be submitted within 15 days of trip completion. "
            "Meal allowance during outstation travel is capped at Rs. 800 per day. "
            "Cab receipts above Rs. 500 require GST invoice copies. "
            "Laptop repair expenses are covered directly by the IT department."
        ),
    }
    for name, content in files.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)


def load_and_chunk_docs(folder="docs"):
    chunks = []
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".txt"):
            continue
        filepath = os.path.join(folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read().strip()
        sentences = [s.strip() + "." for s in text.split(".") if s.strip()]
        for idx, sent in enumerate(sentences, start=1):
            chunks.append({
                "source": f"{filename} (Chunk {idx})",
                "text": sent
            })
    return chunks


class SimpleRAG:
    def __init__(self, chunks, threshold=0.35):
        self.chunks = chunks
        self.threshold = threshold
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        texts = [c["text"] for c in chunks]
        self.embeddings = self.model.encode(texts, normalize_embeddings=True)

    def ask(self, question, top_k=2):
        q_emb = self.model.encode([question], normalize_embeddings=True)[0]
        scores = np.dot(self.embeddings, q_emb)
        top_indices = np.argsort(scores)[::-1][:top_k]

        best_score = float(scores[top_indices[0]])
        print(f"\nQuestion: {question}")
        print("-" * 55)

        if best_score < self.threshold:
            print("Answer: Not in the documents. I cannot answer this from the provided files.")
            print(f"(Top similarity score: {best_score:.2f} — below threshold {self.threshold})")
            return

        top_chunk = self.chunks[top_indices[0]]
        print(f"Answer: {top_chunk['text']} [Source: {top_chunk['source']}]")
        print("\nRetrieved Passages:")
        for rank, idx in enumerate(top_indices, start=1):
            c = self.chunks[idx]
            print(f"  {rank}. [{c['source']}] (Score: {scores[idx]:.2f}) -> \"{c['text']}\"")


if __name__ == "__main__":
    prepare_sample_docs()
    all_chunks = load_and_chunk_docs()
    rag = SimpleRAG(all_chunks, threshold=0.35)

    # Test 1: Answerable from leave_policy.txt
    rag.ask("How many annual leaves do employees get and how many can carry forward?")

    # Test 2: Answerable from expense_rules.txt
    rag.ask("What is the daily meal allowance for outstation travel?")

    # Test 3: Out-of-scope question (tests honest refusal)
    rag.ask("What is the company maternity leave duration or health insurance limit?")
  
