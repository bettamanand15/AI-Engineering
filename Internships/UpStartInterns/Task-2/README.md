# Task 02 - Structured Output

I made a small Python script that takes a customer message and returns clean JSON that my code can trust.

LLMs sometimes give wrong JSON. Like they send `"priority": "high"` instead of a number, or they add json markdown on top. My script checks that and fixes it.

## What I used

- Python
- Pydantic for schema and validation

## How it works

1. I defined a schema called `SupportTicket`. It has customer name, order id, issue category, priority (1 to 5), and refund requested (true/false).
2. The model returns JSON. My code cleans it first, then validates it with Pydantic.
3. If validation fails, I don't just retry blindly. I send the exact error back to the model and ask it to fix only that part.
4. It retries up to 3 times. If it still fails, it raises an error instead of giving bad data.

For now I used a mock model response so anyone can run it without an API key. Attempt 1 is wrong on purpose, attempt 2 gets fixed after the error feedback.

## How to run

```bash
pip install pydantic
python structured_extractor.py
```

## Sample output
```
[Attempt 1] Requesting structured JSON...
[Attempt 1] Validation failed. Triggering repair retry...
[Attempt 2] Requesting structured JSON...
[Attempt 2] Validation passed!

Clean Typed JSON Output:
{
  "customer_name": "Kiran Rao",
  "order_id": "ORD-4821",
  "issue_category": "damaged_item",
  "priority": 4,
  "refund_requested": true
}
```
