from pathlib import Path

REQUIRED_FOLDERS = [
    "ExamenPortfolio",
    "ExamenPortfolio/Planning",
    "ExamenPortfolio/Planning/A1",
    "ExamenPortfolio/Planning/A2",
    "ExamenPortfolio/Ontwerpen",
    "ExamenPortfolio/Ontwerpen/B1",
    "ExamenPortfolio/Ontwerpen/B2"
]

def ensure_structure(base_path: Path):
    for folder in REQUIRED_FOLDERS:
        (base_path / folder).mkdir(parents=True, exist_ok=True)
