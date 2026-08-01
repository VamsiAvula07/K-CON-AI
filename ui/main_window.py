from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
)

from ui.voice_page import Sidebar
from ui.chat import Chat
from ui.chat_input import ChatInput

app = QApplication([])

window = QMainWindow()
window.setWindowTitle("K-CON AI")
window.resize(1200, 700)

central = QWidget()
window.setCentralWidget(central)

# Main horizontal layout
layout = QHBoxLayout()
central.setLayout(layout)

# Left sidebar
sidebar = Sidebar()

# Right side
chat = Chat()
chat_input = ChatInput(chat)

right_widget = QWidget()
right_layout = QVBoxLayout()

right_widget.setLayout(right_layout)

right_layout.addWidget(chat)
right_layout.addWidget(chat_input)

# Add to main window
layout.addWidget(sidebar, 1)
layout.addWidget(right_widget, 4)

window.show()

app.exec()