from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QVBoxLayout


class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        buttons = [
            "🏠 Dashboard",
            "🏗 Primavera",
            "📊 MS Project",
            "📐 AutoCAD",
            "📄 Documents",
            "🎤 Voice",
            "⚙ Settings"
        ]

        for text in buttons:
            button = QPushButton(text)
            layout.addWidget(button)

        layout.addStretch()

        self.setLayout(layout)