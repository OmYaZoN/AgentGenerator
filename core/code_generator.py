import os
from core.models import call_llm

CODER_MODEL = "kwaipilot/kat-coder-pro:free"
MAX_LINES = 300


def _limit(code: str, file: str):
    if len(code.splitlines()) > MAX_LINES:
        raise RuntimeError(f"{file} too large")
    return code


def generate_file(file_name: str, description: str) -> str:
    base_prompt = f"""
You are generating ONLY the file {file_name} for a GENERATED AGENT.

ABSOLUTE RULES:
- Output RAW code only (no markdown, no backticks)
- The user will run this using: streamlit run app.py
- Use OpenAI Python SDK
- Route ALL requests via OpenRouter using:
  base_url="https://openrouter.ai/api/v1"
- Read API key ONLY from OPENROUTER_API_KEY
- Use a MINIMAL LangGraph template (1 node)
- No CLI, no input(), no print()
- Keep code short, clean, deterministic

AGENT DESCRIPTION:
{description}
"""

    if file_name == "agent.py":
        base_prompt += """
Implement:
- LangGraph with ONE node calling the LLM
- run_agent(user_input: str) -> str
"""

    elif file_name == "app.py":
        base_prompt += """
Implement:
- Streamlit UI
- Text area for input
- Button to run agent
- Display output
"""

    return _limit(call_llm(base_prompt, CODER_MODEL), file_name)


def generate_code(plan: dict, base_dir: str) -> str:
    project_dir = os.path.join(base_dir, "agent_project")
    os.makedirs(project_dir, exist_ok=True)

    for file in plan["files"]:
        if file == "requirements.txt":
            code = "\n".join(plan["dependencies"]) + "\n"

        elif file == "README.md":
            code = f"""# Generated AI Agent

This is a Streamlit-based AI agent using **OpenRouter**.

## Setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export OPENROUTER_API_KEY=sk-xxxx
⚠️ Do NOT use OPENAI_API_KEY

Run
streamlit run app.py


"""

        else:
            code = generate_file(file, plan["description"])

        with open(os.path.join(project_dir, file), "w", encoding="utf-8") as f:
            f.write(code)

    return project_dir
