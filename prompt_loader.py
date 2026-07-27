from pathlib import Path

def load_system_prompt() -> str:
    prompt_path = Path("system_prompt.txt")

    if not prompt_path.exists():
        raise FileNotFoundError("system_prompt.txt not found.")

    return prompt_path.read_text(encoding="utf-8").strip()