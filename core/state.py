from typing import TypedDict, Dict, Any

class AgentGenState(TypedDict):
    user_prompt: str
    analysis: Dict[str, Any]
    framework: str
    project_plan: Dict[str, Any]
    zip_bytes: bytes   # ✅ REQUIRED