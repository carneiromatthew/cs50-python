import json
from pathlib import Path

DEFAULT_PATH = Path("planner.json")


def load_tasks(path: Path = DEFAULT_PATH) -> list[dict]:
    """
    Return a list of task dicts from JSON.
    If the file doesn't exist, return an empty list.
    """
    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            return []
        # Ensure each item is a dict (basic sanity check)
        return [item for item in data if isinstance(item, dict)]
    except (json.JSONDecodeError, OSError):
        # If file is corrupt/unreadable, start fresh (Phase 1 simplicity)
        return []


def save_tasks(tasks: list[dict], path: Path = DEFAULT_PATH) -> None:
    """
    Save a list of task dicts to JSON.
    """
    with path.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
