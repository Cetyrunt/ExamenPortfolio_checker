from PySide6.QtWidgets import QPushButton, QFileDialog

class Button(QPushButton):
    def __init__(self, parent=None):
        super().__init__("Select Working Directory", parent)
        self.clicked.connect(self.select_folder)

    def select_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Working Directory")
        if folder:
            print("Selected folder:", folder)
