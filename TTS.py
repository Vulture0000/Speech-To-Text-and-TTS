import pyttsx3

def text_to_speech(text):
    engine = pyttsx3.init()

    # change voice
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # change index

    engine.say(text)
    engine.runAndWait()
