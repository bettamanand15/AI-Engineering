import json
import os
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

# 1. Define the strict schema
class SupportTicket(BaseModel):
    customer_name: str = Field(min_length=1)
    order_id: str = Field(pattern=r"^ORD-\d{4}$")
    issue_category: Literal["billing", "delivery", "damaged_item", "other"]
    priority: int = Field(ge=1, le=5)
    refund_requested: bool

def clean_json_text(raw: str) -> str:
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        text = "\n".join(line for line in lines if not line.strip().startswith("```"))
    return text.strip()

# Simulated model call (replace body with OpenAI/Gemini/Ollama call when API key is set)
def call_llm(prompt: str, attempt: int) -> str:
    # Attempt 1 intentionally simulates a common LLM mistake (wrong type & invalid category)
    if attempt == 1:
        return '''```json
        {
          "customer_name": "Kiran Rao",
          "order_id": "ORD-4821",
          "issue_category": "broken_box",
          "priority": "high",
          "refund_requested": "yes"
        }
        ```'''
    # Attempt 2 simulates the model fixing the errors after seeing the validation feedback
    return '''{
      "customer_name": "Kiran Rao",
      "order_id": "ORD-4821",
      "issue_category": "damaged_item",
      "priority": 4,
      "refund_requested": true
    }'''

def extract_reliable_ticket(customer_message: str, max_retries: int = 3) -> SupportTicket:
    schema_hint = json.dumps(SupportTicket.model_json_schema(), indent=2)
    prompt = (
        f"Extract support ticket details from the message below.\n"
        f"Return ONLY raw JSON matching this schema:\n{schema_hint}\n\n"
        f"Message: {customer_message}"
    )

    last_error = ""
    for attempt in range(1, max_retries + 1):
        print(f"[Attempt {attempt}] Requesting structured JSON...")
        raw_output = call_llm(prompt, attempt)
        cleaned_output = clean_json_text(raw_output)

        try:
            # 2. Validate JSON structure and data types
            ticket = SupportTicket.model_validate_json(cleaned_output)
            print(f"[Attempt {attempt}] Validation passed!\n")
            return ticket
        except ValidationError as err:
            last_error = str(err)
            print(f"[Attempt {attempt}] Validation failed. Triggering repair retry...")
            # 3. Repair path: append exact validation errors for the next retry
            prompt = (
                f"Your previous JSON output failed schema validation.\n"
                f"Errors:\n{last_error}\n\n"
                f"Previous output:\n{cleaned_output}\n\n"
                f"Fix all errors and return ONLY valid JSON matching the schema."
            )

    raise RuntimeError(f"Failed to get valid JSON after {max_retries} attempts: {last_error}")

if __name__ == "__main__":
    sample_email = (
        "Hi team, this is Kiran Rao. My order ORD-4821 arrived today but the screen is cracked. "
        "Please process a refund urgently."
    )
    result = extract_reliable_ticket(sample_email)
    print("Final Verified Python Object:", repr(result))
    print("Clean Typed JSON Output:")
    print(result.model_dump_json(indent=2))