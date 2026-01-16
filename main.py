import speech_recognition as sr
import pyttsx3
from datetime import datetime
import random

def speak(text):
    engine=pyttsx3.init()
    engine.setProperty('rate',150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r=sr.Recognizer()
    with sr.Microphone()as source:
        print("Speak now...")
        audio=r.listen(source)
    try:
        command=r.recognize_google(audio)
        print(f"You said : {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("Could not understand.")
    except sr.RequestError as e:
        print(f"API ERROR: {e}")
    return ""

def respond_to_command(command):
    if "hello"in command:
        speak("Hi there ! How can I help you today")
    elif "your name" in command:
        speak("I am your Python voice assistant.")
    elif "time" in command:
        now=datetime.now().strfttime("%H:%M")
        speak(f"The time is {now}")
    elif "joke" in command:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why did the computer go to the doctor? Because it caught a virus.",
            "Why was the math book sad? It had too many problems."
        ]
        speak(random.choice(jokes))
    elif "exit" in command or "stop" in command:
        speak("Good bye cutie!!!")
        return False
    else:
        speak("I'm not sure how to help with that")
    return True

def main():
    speak("Voice assistant activated. Say something !")
    while True:
        command=get_audio()
        if command and not respond_to_command(command):
            break

if __name__=="__main__":
    main()


    
