def select_framework(analysis: dict) -> str:
    if analysis.get("needs_state"):
        return "langgraph"
    return "langchain"
