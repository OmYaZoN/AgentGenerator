def plan_project(user_prompt: str, framework: str) -> dict:
    return {
        "framework": framework,
        "description": user_prompt,
        "files": {
            "app.py": None,
            "agent.py": None,
            "requirements.txt": None,
            "README.md": None
        }
    }
