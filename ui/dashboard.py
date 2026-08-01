from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QFrame,
)

class Dashboard(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("👋 Welcome Krishna")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        subtitle = QLabel("Your Intelligent Construction Co-Pilot")

        card = QFrame()

        card.setStyleSheet("""
            QFrame{
                background:#2b2b2b;
                border-radius:15px;
                padding:15px;
            }
        """)

        card_layout = QVBoxLayout()

        card_layout.addWidget(QLabel("📅 Today's Tasks"))

        card_layout.addWidget(QLabel("✅ Review Primavera Schedule"))

        card_layout.addWidget(QLabel("✅ Update Site Progress"))

        card_layout.addWidget(QLabel("✅ Generate Weekly Report"))

        card.setLayout(card_layout)

        layout.addWidget(title)

        layout.addWidget(subtitle)

        layout.addSpacing(20)

        layout.addWidget(card)

        layout.addStretch()

        self.setLayout(layout)