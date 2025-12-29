import os
from core.models import call_llm
from core.sanitizer import sanitize_code

CODER_MODEL = "kwaipilot/kat-coder-pro:free"


def generate_code(plan: dict, base_dir: str) -> str:
    project_dir = os.path.join(base_dir, "agent_project")
    os.makedirs(project_dir, exist_ok=True)

    for file_name in plan["files"]:
        content = generate_file(file_name, plan)
        content = sanitize_code(content)

        with open(os.path.join(project_dir, file_name), "w") as f:
            f.write(content)

    return project_dir


def generate_file(file_name: str, plan: dict) -> str:
    if file_name == "requirements.txt":
        return "\n".join(plan["dependencies"]) + "\n"

    if file_name == "README.md":
        return f"""# Generated Agent

## Description
{plan['description']}

## Setup Instructions

### 1. Create virtual environment
python -m venv venv
source venv/bin/activate

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the agent
python app.py

## Requirements
- Python 3.10+
"""

    prompt = f"""
Generate `{file_name}` for an AI agent.

Framework: {plan['framework']}
Rules:
- Use only public APIs
- No merge_* imports
- No duplicate imports
- Clean minimal Python code
"""

    return call_llm(prompt, CODER_MODEL)
