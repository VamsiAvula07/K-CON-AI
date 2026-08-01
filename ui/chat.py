from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QTextEdit
from PySide6.QtWidgets import QVBoxLayout


class Chat(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)

        self.chat.append("🤖 <b>K-CON AI</b>")
        self.chat.append("Welcome Krishna!")
        self.chat.append("How can I help you today?<br>")

        layout.addWidget(self.chat)

        self.setLayout(layout)

    def add_message(self, sender, message):
     print(f"add_message called: {sender} -> {message}")

     if sender == "user":
        self.chat.append(f"<br>👤 <b>You:</b> {message}")
     else:
        self.chat.append(f"🤖 <b>K-CON AI:</b> {message}")