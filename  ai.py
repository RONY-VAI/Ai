import os
import subprocess
import speech_recognition as sr
from gtts import gTTS
import playsound
import time

def talk(text, lang='en'):
    tts = gTTS(text=text, lang=lang)
    filename = "voice.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"User said: {command}")
            return command.lower()
        except Exception as e:
            print("Could not understand audio")
            return ""

def make_call(number):
    subprocess.run(['termux-telephony-call', number])

def main():
    talk("Hello Sir, I am your AI assistant.")
    while True:
        command = listen()
        if 'call' in command:
            talk("Please say the phone number.")
            number = listen()
            make_call(number)
            talk(f"Calling {number}")
        elif 'stop' in command or 'exit' in command:
            talk("Goodbye Sir.")
            break
        else:
            talk("I did not understand that.")

if __name__ == "__main__":
    main()