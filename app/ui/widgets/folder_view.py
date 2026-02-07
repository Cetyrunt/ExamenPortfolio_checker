from PySide6.QtWidgets import QListWidget

class FolderView(QListWidget):
    def show_folders(self, folders):
        self.clear()
        for folder in folders:
            self.addItem(folder.name)
