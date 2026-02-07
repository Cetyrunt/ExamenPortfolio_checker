from PySide6.QtWidgets import QMainWindow, QFileDialog, QInputDialog
from app.ui.layouts import create_main_layout
from app.controllers.folder_controller import FolderController
from pathlib import Path
from app.utils.check_config import save_config, check_config
from app.ui.widgets.choose_working_dir import WorkingDirSelector
import sys
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Folder Viewer")

        config_path = Path("config.json")
        selector = WorkingDirSelector(config_path)
        working_dir = selector.working_dir

        if not working_dir:
            # User cancelled folder selection
            sys.exit()
            return

        # Pass working_dir to your FolderController or whatever needs it
        self.controller = FolderController(working_dir)
        self.setCentralWidget(create_main_layout(self.controller))
