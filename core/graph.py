import time
import tempfile
from langgraph.graph import StateGraph
from core.state import AgentGenState
from core.prompt_analyzer import analyze_prompt
from core.framework_selector import select_framework
from core.project_planner import plan_project
from core.code_generator import generate_code
from core.zip_builder import build_zip, build_zip_bytes


def build_graph(progress_callback=None):

    start_time = time.time()

    def update(progress, message):
        elapsed = time.time() - start_time
        remaining = max(int((elapsed / max(progress, 1)) * (100 - progress)), 0)
        if progress_callback:
            progress_callback(progress, f"{message} (~{remaining}s remaining)")

    def analyze_node(state: AgentGenState):
        update(10, "Analyzing prompt")
        state["analysis"] = analyze_prompt(state["user_prompt"])
        return state

    def framework_node(state: AgentGenState):
        update(25, "Selecting framework")
        state["framework"] = select_framework(state["analysis"])
        return state

    def plan_node(state: AgentGenState):
        update(40, "Planning project")
        state["project_plan"] = plan_project(
            state["user_prompt"], state["framework"]
        )
        return state

    def generate_node(state: AgentGenState):
        update(70, "Generating code")

        with tempfile.TemporaryDirectory() as tmp:
            project_path = generate_code(
                state["project_plan"],
                tmp
            )

            zip_bytes = build_zip_bytes(project_path)
            state["zip_bytes"] = zip_bytes

        update(100, "Agent ready")
        return state

    graph = StateGraph(AgentGenState)
    graph.add_node("analyze", analyze_node)
    graph.add_node("framework", framework_node)
    graph.add_node("plan", plan_node)
    graph.add_node("generate", generate_node)

    graph.set_entry_point("analyze")
    graph.add_edge("analyze", "framework")
    graph.add_edge("framework", "plan")
    graph.add_edge("plan", "generate")

    return graph.compile()
