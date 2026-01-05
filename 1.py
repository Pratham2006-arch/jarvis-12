import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""

def greet():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning, sir.")
    elif hour < 18:
        speak("Good afternoon, sir.")
    else:
        speak("Good evening, sir.")
    speak("How may I help you, sir?")

def run_jarvis():
    greet()
    while True:

        command = listen()

        if "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google.")
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube.")
        elif "open notepad" in command:
            os.system("notepad.exe")
            speak("Opening Notepad.")
        elif "open chrome" in command:
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
            speak("Opening Chrome.")
        elif "time" in command:
            time = datetime.datetime.now().strftime('%I:%M %p')
            speak(f"The time is {time}")
        elif "exit" in command or "stop" in command:
            speak("Goodbye, sir.")
            break
        else:
            speak("Sorry, I don't understand that command.")

run_jarvis()
