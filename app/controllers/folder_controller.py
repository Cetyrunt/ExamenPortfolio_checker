from pathlib import Path
from app.core.folder_structure import ensure_structure
from app.core.folder_scanner import list_subfolders

class FolderController:
    def __init__(self, path):
        self.view = None
        self.base_path = path

        ensure_structure(self.base_path)

    def attach_view(self, view):
        self.view = view
        self.refresh()

    def refresh(self):
        folders = list_subfolders(self.base_path / "ExamenPortfolio")
        self.view.show_folders(folders)
