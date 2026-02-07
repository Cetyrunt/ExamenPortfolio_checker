from PySide6.QtWidgets import QMainWindow
from app.ui.layouts import create_main_layout
from app.controllers.folder_controller import FolderController
from PySide6.QtWidgets import QFileDialog
from pathlib import Path
from app.utils.check_config import save_config, check_config

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Folder Viewer")

        config_path = Path("config.json")

        working_dir = check_config(config_path)
        if not working_dir:
            working_dir = Path(QFileDialog.getExistingDirectory(None, "Select Working Directory"))
            save_config(config_path, working_dir)
        
        self.controller = FolderController(working_dir)
        self.setCentralWidget(create_main_layout(self.controller))
