import os
from core.models import call_llm

CODER_MODEL = "kwaipilot/kat-coder-pro:free"


def generate_code(plan: dict, base_dir: str) -> str:
    project_dir = os.path.join(base_dir, "agent_project")
    os.makedirs(project_dir, exist_ok=True)

    for file_name in plan["files"]:
        content = generate_file(file_name, plan)
        with open(os.path.join(project_dir, file_name), "w") as f:
            f.write(content)

    return project_dir


def generate_file(file_name: str, plan: dict) -> str:
    if file_name == "requirements.txt":
        return "langchain\nlanggraph\nrequests\n"

    prompt = f"""
Generate `{file_name}` for an AI agent project.

Framework: {plan['framework']}
Agent description: {plan['description']}

Rules:
- Python only
- Minimal, clean code
- No explanations
"""

    return call_llm(prompt, model=CODER_MODEL)
