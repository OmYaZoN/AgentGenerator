from core.models import call_llm

PLANNER_MODEL = "mistralai/devstral-2512:free"


def analyze_prompt(user_prompt: str) -> dict:
    prompt = f"""
Analyze the following agent description.

Return JSON with:
- needs_state (true/false)
- task_type
- complexity (simple/multi-step)

Description:
{user_prompt}

Return ONLY JSON.
"""

    response = call_llm(prompt, model=PLANNER_MODEL)

    # Phase-1 safe heuristic fallback
    return {
        "needs_state": "state" in response.lower(),
        "task_type": "general",
        "complexity": "simple"
    }
