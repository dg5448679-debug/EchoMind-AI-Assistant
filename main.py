import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
import google.generativeai as genai

# ---------------- AI CONFIG ----------------
API_KEY = "AIzaSyCQhBLszGDf3AuMipuOd706y6yH1MA3V4A"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("models/gemini-flash-latest")
# ---------------- VOICE ENGINE ----------------
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- LISTEN FUNCTION ----------------
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except:
        return ""

# ---------------- AI RESPONSE ----------------
def ask_ai(prompt):

    try:
        response = model.generate_content(prompt)

        print(response)

        return response.text

    except Exception as e:
        print("AI Error:", e)

        return "Sorry, I could not process that."

# ---------------- MAIN LOOP ----------------
speak("Hello, I am EchoMind. How can I help you?")

while True:

    command = listen()

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    elif "open vscode" in command:
        speak("Opening Visual Studio Code")
        os.system("code")

    elif "exit" in command:
        speak("Goodbye")
        break

    elif command != "":
        speak("Thinking...")

        answer = ask_ai(command)

        print("AI Response:", answer)

        speak(answer[:300])