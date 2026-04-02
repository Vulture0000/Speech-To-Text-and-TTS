import speech_recognition as sr
import TTS

# create recognizer
recognizer = sr.Recognizer()
def recognize_speech():
    # use microphone
    with sr.Microphone() as source:
        print("🎤 Speak something...")
        
        recognizer.adjust_for_ambient_noise(source)  # reduce noise
        audio = recognizer.listen(source)

    try:
        # convert speech to text
        text = recognizer.recognize_google(audio)
        
        print("You said:", text)
        
        # ✅ stored in variable
        user_input = text

    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
        user_input = ""

    except sr.RequestError:
        print("API unavailable")
        user_input = ""

    print("Stored variable:", user_input)

    TTS.text_to_speech(user_input)

if __name__ == "__main__":
    recognize_speech()