import speech_recognition as sr
import pyttsx3
import webbrowser
import time

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("🗣️ You said:", command)
        return command.lower()
    except:
        return ""

while True:
    command = listen()

    # WAKE WORD
    if "jarvis" in command:
        speak("Yes")

        time.sleep(0.5)
        command = listen()   # listen AGAIN for command
        print("📌 Command:", command)

        if "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com/")

        elif "stop" in command or "exit" in command:
            speak("Goodbye")
            break
        import os

       