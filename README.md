# 🎤 Voice Assistant (Speech-to-Text + Text-to-Speech)

This project is a simple voice assistant built with Python. It:

* Takes voice input from the microphone
* Converts speech to text
* Stores it in a variable
* Converts the text back to speech

---

## 📁 Project Structure

```
TextToSpeech/
│── speechRecognition.py   # Speech → Text
│── TTS.py                 # Text → Speech
```

---

## ⚙️ Prerequisites

Make sure you have:

* Python 3.7 – 3.12 installed
* Microphone enabled

---

## 🚀 Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv .venv
```

---

### 2. Activate Virtual Environment

#### Windows (PowerShell):

```bash
.venv\Scripts\activate
```

#### Windows (CMD):

```bash
.venv\Scripts\activate.bat
```

#### Mac/Linux:

```bash
source .venv/bin/activate
```

---

### 3. Install Required Packages

```bash
pip install SpeechRecognition pyttsx3
```

---

### 4. Install PyAudio (Important for Microphone)

#### Windows:

```bash
pip install pipwin
pipwin install pyaudio
```

#### Mac:

```bash
brew install portaudio
pip install pyaudio
```

#### Linux:

```bash
sudo apt install portaudio19-dev
pip install pyaudio
```

---

## ▶️ How to Run the Program

```bash
python speechRecognition.py
```

---

## 🎯 How It Works

1. The program listens to your voice using the microphone
2. Converts speech to text using Google Speech Recognition
3. Stores the result in a variable (`user_input`)
4. Passes the text to the TTS module
5. Speaks the text aloud using `pyttsx3`

---

## 📌 Example Output

```
🎤 Speak something...
You said: hello how are you
Stored variable: hello how are you
```

---

## ⚠️ Notes

* Requires internet for speech recognition (Google API)
* Ensure microphone permissions are enabled
* If `pyaudio` fails, use `pipwin` (Windows)

---

## 🔧 Customization

### Change Voice (TTS.py)

```python
engine.setProperty('voice', voices[0].id)
```

### Add Commands

```python
if "hello" in user_input.lower():
    print("Hi there!")
```

---

