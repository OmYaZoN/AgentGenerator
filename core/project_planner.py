def plan_project(user_prompt: str, framework: str) -> dict:
    dependencies = [
        "langchain",
        "langgraph",
        "requests"
    ]

    return {
        "framework": framework,
        "description": user_prompt,
        "dependencies": dependencies,
        "files": {
            "app.py": None,
            "agent.py": None,
            "requirements.txt": None,
            "README.md": None
        }
    }
