import zipfile
from pathlib import Path
from io import BytesIO

def build_zip(project_dir: str, output_dir: str) -> str:
    print(f"[DEBUG] Zipping project_dir: {project_dir}", flush=True)
    print(f"[DEBUG] Output dir: {output_dir}", flush=True)

    zip_path = Path(output_dir) / "agent_project.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for path in Path(project_dir).rglob("*"):
            print(f"[DEBUG] Adding to zip: {path}", flush=True)
            zipf.write(path, path.relative_to(project_dir))

    print("[DEBUG] Zip creation finished", flush=True)
    return str(zip_path)


def build_zip_bytes(project_dir: str) -> bytes:
    buffer = BytesIO()

    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zipf:
        for path in Path(project_dir).rglob("*"):
            zipf.write(path, path.relative_to(project_dir))

    buffer.seek(0)
    return buffer.read()