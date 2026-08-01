from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        title = QLabel("🏠 Dashboard")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        layout.addWidget(QLabel("👋 Welcome Krishna"))

        layout.addWidget(QLabel("Construction Operating System"))

        layout.addStretch()

        self.setLayout(layout)