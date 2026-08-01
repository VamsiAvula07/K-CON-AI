from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QHBoxLayout


class Header(QWidget):

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout()

        title = QLabel("🏗 K-CON AI")
        title.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
        """)

        status = QLabel("🟢 Ready")

        layout.addWidget(title)
        layout.addStretch()
        layout.addWidget(status)

        self.setLayout(layout)