from pathlib import Path

def list_subfolders(path: Path) -> list[Path]:
    if not path.exists():
        return []
    return [p for p in path.iterdir() if p.is_dir()]

def list_child_folders(base_path: Path, folder_name: str) -> list[Path]:
    target = base_path / folder_name
    if not target.exists():
        return []
    return list_subfolders(target)

def list_folder_content(path: Path):
    for item in path.iterdir():
        print(item.name, "Folder" if item.is_dir() else "File")