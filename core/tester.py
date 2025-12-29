import subprocess
import tempfile
import os
import sys


def test_agent(project_files: dict, user_input: str) -> str:
    """
    Runs the generated agent in isolation and returns output
    """

    with tempfile.TemporaryDirectory() as tmp:
        for name, content in project_files.items():
            with open(os.path.join(tmp, name), "w") as f:
                f.write(content)

        env = os.environ.copy()
        if "OPENROUTER_API_KEY" not in env:
            return "❌ OPENROUTER_API_KEY not set"

        try:
            result = subprocess.run(
                [sys.executable, "app.py"],
                input=user_input,
                text=True,
                cwd=tmp,
                capture_output=True,
                timeout=30,
            )
            return result.stdout or result.stderr
        except Exception as e:
            return str(e)
