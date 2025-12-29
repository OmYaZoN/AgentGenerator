def select_framework(analysis: dict) -> str:
    return "langgraph" if analysis.get("needs_state") else "langchain"
