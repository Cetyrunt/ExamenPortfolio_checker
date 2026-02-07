from PySide6.QtWidgets import QWidget, QVBoxLayout
from app.ui.widgets.folder_view import FolderView
from app.ui.widgets.choose_working_dir import Button

def create_main_layout(controller):
    widget = QWidget()
    layout = QVBoxLayout(widget)

    folder_view = FolderView()
    controller.attach_view(folder_view)

    button = Button()
    
    layout.addWidget(button)
    layout.addWidget(folder_view)
    
    return widget
