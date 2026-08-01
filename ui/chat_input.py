from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QLineEdit
from PySide6.QtWidgets import QHBoxLayout
from brain.brain import Brain
from memory.memory import Memory
from voice.text_to_speech import TextToSpeech


class ChatInput(QWidget):

    def __init__(self, chat):
        super().__init__()
        self.memory = Memory()

        self.speaker = TextToSpeech()

        self.chat = chat

        self.brain = Brain()

        layout = QHBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Ask K-CON AI...")

        self.send_button = QPushButton("➤")

        layout.addWidget(self.input)
        layout.addWidget(self.send_button)

        self.setLayout(layout)

        self.send_button.clicked.connect(self.send_message)

    def send_message(self):
        print("Button Clicked!")

        text = self.input.text().strip()

        print("Text:", text)

        if text == "":
            print("Empty message")
            return

        print("Adding user message")
        self.chat.add_message("user", text)
        

        print("Adding AI message")
        reply = self.brain.ask(text)
        
        self.memory.save(text, reply)

        self.chat.add_message("ai", reply)

        self.speaker.speak(reply)

        self.input.clear()