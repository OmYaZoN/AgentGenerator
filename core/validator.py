import re



REQUIRED_FILES = {
    "agent.py",
    "app.py",
    "requirements.txt",
    "README.md",
    "openrouter_client.py",
}


def validate_generated_project(files: dict):
    """
    files: dict[str, str] -> filename -> content
    Raises ValueError if validation fails
    """

    # 1️⃣ Required files
    missing = REQUIRED_FILES - files.keys()
    if missing:
        raise ValueError(f"Missing required files: {missing}")

    for name, content in files.items():
        if not isinstance(content, str):
            raise ValueError(
                f"Invalid content for {name}: expected string, got {type(content)}"
            )


    if "openai" in content:
        if "OPENROUTER_API_KEY" not in content:
            raise ValueError(
                "OpenAI SDK must use OPENROUTER_API_KEY"
            )


    # 3️⃣ openrouter_client usage consistency
    if "openrouter_client" in files["agent.py"]:
        if "openrouter_client.py" not in files:
            raise ValueError(
                "agent.py references openrouter_client but file is missing"
            )

    # 4️⃣ agent.py responsibility check
    if re.search(r"while\s+True|input\(|print\(", files["agent.py"]):
        raise ValueError(
            "agent.py contains I/O or control loops (responsibility violation)"
        )

    if "openai" in content:
        if "openrouter.ai/api/v1" not in content:
            raise ValueError(
                "OpenAI SDK used without OpenRouter base_url"
            )

    


