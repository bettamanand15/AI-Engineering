# Task 03 - Retrieval-Augmented Answers (RAG)

I built a small Python script that answers questions from my own documents instead of guessing from model memory.

It splits the documents into chunks, embeds them, finds the closest passages, and shows the answer with its source. If the answer is not in the files, it says so honestly.

## What I used

- Python
- `sentence-transformers` (`all-MiniLM-L6-v2`) for embeddings
- `numpy` for cosine similarity

## Decisions I made

1. **Sentence-level chunking:** I split the text by sentence so each chunk has one clear fact. This avoids cutting numbers or rules in half.
2. **No API key:** I used a local model so anyone can run this repo without a paid key or a database.
3. **Threshold of 0.35:** If the best match scores below 0.35, the script says "Not in the documents" instead of guessing.
4. **Sample docs:** The script creates `docs/leave_policy.txt` and `docs/expense_rules.txt` automatically if they are missing.

## How to run
```
pip install sentence-transformers numpy
python rag_qa.py
```
## Sample output

~~~text
Question: What is the daily meal allowance for outstation travel?
Answer: Meal allowance during outstation travel is capped at Rs. 800 per day. [Source: expense_rules.txt (Chunk 2)]

Retrieved Passages:
    1. [expense_rules.txt (Chunk 2)] -> "Meal allowance during outstation travel is capped at Rs. 800 per day."

Question: What is the capital of France?
Answer: Not in the documents. I cannot answer this from the provided files.
~~~
