from pathlib import Path
from app.core.folder_structure import ensure_structure
from app.core.folder_scanner import list_subfolders
from app.core.folder_scanner import list_child_folders
from app.ui.widgets.info_card import InfoCard


class FolderController:
    def __init__(self, path):
        self.base_path = path
        self.folder_view = None
        self.card_grid = None

        ensure_structure(self.base_path)

    def attach_folder_view(self, view):
        self.folder_view = view
        self.refresh_folders()

    def attach_card_grid(self, grid):
        self.card_grid = grid

    def refresh_folders(self):
        if not self.folder_view:
            return
        folders = list_subfolders(self.base_path)
        self.folder_view.show_folders(folders)

    def on_folder_selected(self, folder_name):
        if not self.card_grid:
            return
    
        self.card_grid.clear_cards()
    
        subfolders = list_child_folders(self.base_path, folder_name)
        for folder in subfolders:
            self.card_grid.add_card(InfoCard(folder.name, "GOOD"))
