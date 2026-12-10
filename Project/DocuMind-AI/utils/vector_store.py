from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

stored_chunks = []
stored_embeddings = []

""" def create_vector_db(text):
    global stored_chunks, stored_embeddings

    chunks = text.split("\n")

    stored_chunks = chunks
    stored_embeddings = model.encode(chunks)


def search(query):
    global stored_chunks, stored_embeddings

    query_embedding = model.encode([query])[0]

    similarities = np.dot(stored_embeddings, query_embedding)

    top_indices = np.argsort(similarities)[-3:]

    results = [stored_chunks[i] for i in top_indices]

    return " ".join(results)

stored_text = "" """

def create_vector_db(text):
    global stored_text
    stored_text = text
    print("✅ Text stored")

def search(query):
    global stored_text

    lines = stored_text.split("\n")

    # find best matching line
    for line in lines:
        if query.lower() in line.lower():
            return line

    # fallback (first 500 chars)
    return stored_text[:500]