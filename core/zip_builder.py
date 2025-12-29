import zipfile
from pathlib import Path


def build_zip(project_dir: str) -> str:
    zip_path = "agent_project.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for path in Path(project_dir).rglob("*"):
            zipf.write(path, path.relative_to(project_dir))

    return zip_path
