from PySide6.QtWidgets import QWidget, QVBoxLayout, QGridLayout, QScrollArea

class CardGridWidget(QWidget):
    def __init__(self, parent=None, columns=5, spacing=10):
        super().__init__(parent)
        self.columns = columns
        self.spacing = spacing
        self.cards = []

        # Outer layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Scrollable area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        main_layout.addWidget(scroll)

        # Container inside scroll area
        self.container = QWidget()
        self.grid_layout = QGridLayout(self.container)
        self.grid_layout.setSpacing(spacing)
        scroll.setWidget(self.container)

        self.row = 0
        self.col = 0

    def add_card(self, card_widget):
        """Add a card to the next position in the grid."""
        self.grid_layout.addWidget(card_widget, self.row, self.col)
        self.cards.append(card_widget)

        self.col += 1
        if self.col >= self.columns:
            self.col = 0
            self.row += 1

    def clear_cards(self):
        """Remove all cards from the grid."""
        for card in self.cards:
            self.grid_layout.removeWidget(card)
            card.deleteLater()
        self.cards.clear()
        self.row = 0
        self.col = 0
