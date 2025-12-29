import re

def sanitize_code(code: str) -> str:
    # 1. Remove markdown code fences
    code = re.sub(r"```(?:python)?", "", code)
    code = code.replace("```", "")

    lines = code.splitlines()
    seen_imports = set()
    cleaned = []

    for line in lines:
        stripped = line.strip()

        # Skip empty markdown artifacts
        if stripped in {"", "python"}:
            cleaned.append(line)
            continue

        # Remove internal / merge imports
        if stripped.startswith(("import ", "from ")):
            if "merge_" in stripped:
                continue
            if stripped not in seen_imports:
                seen_imports.add(stripped)
                cleaned.append(stripped)
        else:
            cleaned.append(line)

    return "\n".join(cleaned).strip() + "\n"
