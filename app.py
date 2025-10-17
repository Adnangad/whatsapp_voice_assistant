import sys
import speech_recognition as sr
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from script import text_to_speech

r = sr.Recognizer()

audio_data = None

def listen(label: QLabel):
    print("Listening")
    label.setText("Listening")
    global audio_data
    with sr.Microphone() as source:
        audio_data = r.listen(source)

def show_results(label: QLabel):
    global audio_data
    if audio_data is None:
        label.setText("No audio recorded")
        return
    text = text_to_speech(audio_data)
    label.setText(text)
    

def main():
    app = QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle("Whatsapp Voice Assistant")
    window.setGeometry(100, 100, 400, 300)
    
    
    button = QPushButton("Press and Hold to Record", window)
    button.setGeometry(130, 100, 150, 40)

    label = QLabel("Text will appear here", window)
    label.setGeometry(80, 160, 250, 40)
    
    button.pressed.connect(lambda: listen(label))
    button.released.connect(lambda: show_results(label))
    
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()