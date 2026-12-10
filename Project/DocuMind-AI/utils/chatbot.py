import ollama
from utils.vector_store import search

def get_answer(query):
    context = search(query)

    prompt = f"""
    Answer ONLY from this text:
    {context}

    Question: {query}
    Give clear short answer.
    """

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response["message"]["content"]

    return answer, context