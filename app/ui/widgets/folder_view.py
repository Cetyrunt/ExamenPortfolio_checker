from PySide6.QtWidgets import QListWidget
from PySide6.QtCore import Signal

class FolderView(QListWidget):
    folderSelected = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.currentItemChanged.connect(self._on_change)

    def show_folders(self, folders):
        self.clear()
        for folder in folders:
            self.addItem(folder.name)

    def _on_change(self, current, previous):
        if current:
            self.folderSelected.emit(current.text())
