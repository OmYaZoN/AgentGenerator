def sanitize_code(code: str) -> str:
    lines = code.splitlines()
    seen_imports = set()
    cleaned = []

    for line in lines:
        if line.startswith("import ") or line.startswith("from "):
            if "merge_" in line:
                continue
            if line not in seen_imports:
                seen_imports.add(line)
                cleaned.append(line)
        else:
            cleaned.append(line)

    return "\n".join(cleaned)
