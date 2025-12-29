from core.prompt_analyzer import analyze_prompt
from core.framework_selector import select_framework
from core.project_planner import plan_project
from core.code_generator import generate_code
from core.zip_builder import build_zip
import tempfile


def run_pipeline(user_prompt: str, progress_callback=None) -> str:
    def update(progress, message):
        if progress_callback:
            progress_callback(progress, message)

    update(10, "Analyzing agent requirements...")
    analysis = analyze_prompt(user_prompt)

    update(25, "Selecting best framework...")
    framework = select_framework(analysis)

    update(40, "Planning project structure...")
    project_plan = plan_project(user_prompt, framework)

    with tempfile.TemporaryDirectory() as temp_dir:
        update(65, "Generating source code...")
        project_path = generate_code(project_plan, temp_dir)

        update(85, "Packaging ZIP file...")
        zip_path = build_zip(project_path)

    update(100, "Done!")

    return zip_path
