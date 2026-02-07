from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel
from PySide6.QtCore import Qt, Signal

class InfoCard(QFrame):
    clicked = Signal(str)

    def __init__(self, eid, status, parent=None):
        super().__init__(parent)
        self.eid = eid
        self.setObjectName("infoCard")  # important for CSS selector
        self.setFixedSize(100, 100)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.addWidget(QLabel(eid, alignment=Qt.AlignCenter))
        layout.addWidget(QLabel(status, alignment=Qt.AlignCenter))

        # Single stylesheet handles normal + hover
        self.setStyleSheet("""
            QFrame#infoCard {
                background-color: lightgray;
                border-radius: 8px;
                border: 2px solid transparent;
            }
        """)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            print(f"Card clicked: {self.eid}")
            self.clicked.emit(self.eid)


    def enterEvent(self, event):
        self.setStyleSheet("""
            QFrame#infoCard {
                background-color: lightgray;
                border-radius: 8px;
                border: 2px solid gray;
            }
        """)

    def leaveEvent(self, event):
        self.setStyleSheet("""
            QFrame#infoCard {
                background-color: lightgray;
                border-radius: 8px;
                border: 2px solid transparent;
            }
        """)