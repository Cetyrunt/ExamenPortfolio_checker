from pathlib import Path
import json

def check_config(path: Path):
    """Return the stored working directory, or None if config missing or invalid."""
    if path.exists():
        text = path.read_text().strip()
        if not text:  # empty file
            return None
        try:
            config = json.loads(text)
            working_dir = config.get("working_dir")
            return Path(working_dir) if working_dir else None
        except json.JSONDecodeError:
            # invalid JSON
            return None
    return None

def save_config(path, working_dir):
    config = {"working_dir": str(working_dir)}
    path.write_text(json.dumps(config))
