import json
import re
from core.models import call_llm

# Planner / reasoning model
PLANNER_MODEL = "mistralai/devstral-2512:free"


def extract_json(text: str) -> str:
    """
    Extract pure JSON from LLM output.

    Handles cases like:
    ```json
    { ... }
    ```

    or raw JSON:
    { ... }
    """
    text = text.strip()

    # Try to extract JSON inside markdown code fences
    fence_match = re.search(
        r"```(?:json)?\s*(\{.*\})\s*```",
        text,
        re.DOTALL
    )
    if fence_match:
        return fence_match.group(1)

    # Otherwise assume the entire text is JSON
    return text


def validate_schema(data: dict) -> None:
    """
    Validate planner JSON schema strictly.
    Raises ValueError if invalid.
    """
    required_keys = {"needs_state", "task_type", "complexity"}

    if not isinstance(data, dict):
        raise ValueError("Planner output is not a JSON object")

    if not required_keys.issubset(data.keys()):
        raise ValueError(
            f"Planner JSON missing keys: {required_keys - set(data.keys())}"
        )

    if not isinstance(data["needs_state"], bool):
        raise ValueError("needs_state must be boolean")

    if data["complexity"] not in {"simple", "multi-step"}:
        raise ValueError("complexity must be 'simple' or 'multi-step'")


def analyze_prompt(user_prompt: str) -> dict:
    """
    Analyze user prompt and return STRICT, VALIDATED JSON.

    Retries up to 3 times with repair prompts if the LLM
    returns invalid JSON.
    """

    base_prompt = f"""
You are a planner.

Return ONLY valid JSON in EXACTLY this schema:
{{
  "needs_state": true | false,
  "task_type": "research|chat|automation|general",
  "complexity": "simple|multi-step"
}}

Rules:
- Output JSON only
- No markdown
- No explanations
- No extra text

Agent description:
{user_prompt}
"""

    last_raw_output = None
    last_error = None

    for attempt in range(1, 4):
        raw = call_llm(base_prompt, model=PLANNER_MODEL)
        last_raw_output = raw

        try:
            cleaned = extract_json(raw)
            data = json.loads(cleaned)
            validate_schema(data)
            return data

        except Exception as e:
            last_error = str(e)

            # Repair prompt for next attempt
            base_prompt = f"""
Your previous response was INVALID.

Error:
{last_error}

Return ONLY valid JSON in EXACTLY this schema:
{{
  "needs_state": true | false,
  "task_type": "research|chat|automation|general",
  "complexity": "simple|multi-step"
}}

Rules:
- Output JSON only
- No markdown
- No explanations
- No extra text
"""

    # If all retries fail, raise a clear error
    raise ValueError(
        "Planner failed to return valid JSON after 3 attempts.\n\n"
        f"Last raw output:\n{last_raw_output}"
    )
