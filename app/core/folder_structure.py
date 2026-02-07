from pathlib import Path

REQUIRED_FOLDERS = [
    "Planning",
    "Planning/A1",
    "Planning/A2",
    "Ontwerpen",
    "Ontwerpen/B1",
    "Ontwerpen/B2",
    "Ontwerpen/B3"
]

def ensure_structure(base_path: Path):
    for folder in REQUIRED_FOLDERS:
        (base_path / folder).mkdir(parents=True, exist_ok=True)
