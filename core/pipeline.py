import time
import tempfile
from core.prompt_analyzer import analyze_prompt
from core.framework_selector import select_framework
from core.project_planner import plan_project
from core.code_generator import generate_code
from core.zip_builder import build_zip


PIPELINE_STEPS = [
    ("Analyzing agent requirements", 10),
    ("Selecting best framework", 15),
    ("Planning project structure", 15),
    ("Generating source code", 40),
    ("Packaging ZIP file", 20),
]


def run_pipeline(user_prompt: str, progress_callback=None) -> str:
    start_time = time.time()
    completed_progress = 0

    def update(step_weight, message):
        nonlocal completed_progress
        completed_progress += step_weight

        elapsed = time.time() - start_time
        progress_fraction = max(completed_progress / 100, 0.01)
        estimated_total = elapsed / progress_fraction
        remaining = max(int(estimated_total - elapsed), 0)

        if progress_callback:
            progress_callback(
                completed_progress,
                f"{message} (~{remaining}s remaining)"
            )

    update(10, "Analyzing agent requirements")
    analysis = analyze_prompt(user_prompt)

    update(15, "Selecting best framework")
    framework = select_framework(analysis)

    update(15, "Planning project structure")
    project_plan = plan_project(user_prompt, framework)

    with tempfile.TemporaryDirectory() as temp_dir:
        update(40, "Generating source code")
        project_path = generate_code(project_plan, temp_dir)

        update(20, "Packaging ZIP file")
        zip_path = build_zip(project_path)

    return zip_path
