from core.models import call_llm

PLANNER_MODEL = "mistralai/devstral-2512:free"


def analyze_prompt(user_prompt: str) -> dict:
    prompt = f"""
Analyze the following agent description.

Return JSON ONLY:
{{
  "needs_state": true | false,
  "task_type": "string",
  "complexity": "simple" | "multi-step"
}}

Description:
{user_prompt}
"""

    response = call_llm(prompt, PLANNER_MODEL)

    # Phase-1 safe fallback
    return {
        "needs_state": "state" in response.lower(),
        "task_type": "general",
        "complexity": "simple"
    }
