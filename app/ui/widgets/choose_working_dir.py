from PySide6.QtWidgets import QWidget, QFileDialog, QInputDialog
from pathlib import Path
from app.utils.check_config import check_config, save_config

class WorkingDirSelector(QWidget):
    def __init__(self, config_path: Path, parent=None):
        super().__init__(parent)
        self.config_path = config_path
        self.working_dir = self._load_or_prompt()

    def _load_or_prompt(self) -> Path | None:
        # Try to load last folder
        wd = check_config(self.config_path)

        # If missing or deleted, prompt user
        if wd is None or not wd.exists():
            save_config(self.config_path, "")  # clear old config

            parent_folder = QFileDialog.getExistingDirectory(self, "Select Parent Folder")
            if parent_folder:
                folder_name, ok = QInputDialog.getText(self, "New Folder", "Enter folder name:")
                if ok and folder_name:
                    wd = Path(parent_folder) / folder_name
                    wd.mkdir(parents=True, exist_ok=True)
                    print("Created folder:", wd)

            # Save only if user selected/created a folder
            if wd:
                save_config(self.config_path, wd)
            else:
                return None  # user cancelled entirely

        return wd
