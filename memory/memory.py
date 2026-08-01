import json
import os


class Memory:

    def __init__(self):
        self.file = "memory/chat_history.json"

        if not os.path.exists(self.file):
            with open(self.file, "w") as f:
                json.dump([], f)

    def save(self, user, ai):

        with open(self.file, "r") as f:
            history = json.load(f)

        history.append({
            "user": user,
            "ai": ai
        })

        with open(self.file, "w") as f:
            json.dump(history, f, indent=4)