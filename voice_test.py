from voice.speech_to_text import SpeechToText

voice = SpeechToText()

text = voice.listen()

print("You said:", text)