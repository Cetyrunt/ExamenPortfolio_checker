from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel, QSizePolicy
from app.ui.widgets.folder_view import FolderView
from app.ui.widgets.card_grid_widget import CardGridWidget
from app.ui.widgets.info_card import InfoCard
def create_main_layout(controller):
    widget = QWidget()

    # Top-level horizontal layout: left sidebar + right main panel
    main_layout = QHBoxLayout(widget)
    main_layout.setContentsMargins(5, 5, 5, 5)
    main_layout.setSpacing(10)

    # --------------------------
    # LEFT: Folder View (sidebar)
    # --------------------------
    folder_view = FolderView()
    controller.attach_folder_view(folder_view)
    folder_view.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)  # fixed width, full height
    folder_view.setFixedWidth(200)
    main_layout.addWidget(folder_view)
    folder_view.folderSelected.connect(controller.on_folder_selected)

    # --------------------------
    # RIGHT: Vertical layout for grid + bottom panel
    # --------------------------
    right_panel = QWidget()
    right_layout = QVBoxLayout(right_panel)
    right_layout.setContentsMargins(0, 0, 0, 0)
    right_layout.setSpacing(10)

    # Grid of cards
    grid = CardGridWidget(columns=4, spacing=5)
    controller.attach_card_grid(grid)
    grid.setMinimumWidth(550)
    grid.setMinimumHeight(350)
    grid.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    right_layout.addWidget(grid, 3)  # stretch factor 3 → grid gets most space

    # Bottom panel (for info, logs, or controls)
    bottom_panel = QLabel("Bottom Panel: details or controls go here")
    bottom_panel.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
    bottom_panel.setFixedHeight(200)
    bottom_panel.setStyleSheet("background-color: #f0f0f0; border: 1px solid #ccc;")
    right_layout.addWidget(bottom_panel, 1)  # stretch factor 1 → smaller than grid

    main_layout.addWidget(right_panel, 3)  # right panel wider than left sidebar

    return widget
