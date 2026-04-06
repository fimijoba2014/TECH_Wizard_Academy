import pyttsx3 
import datetime
import wikipedia 
import pywhatkit 

# Initialize speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)  # speed of speech
engine.setProperty('voice', engine.getProperty('voices')[1].id)  # female voice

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
    except:
        return ""

def jarvis():
    speak("Hello, I am Jarvis. How can I help you?")
    while True:
        command = listen()
        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")
        elif "play" in command:
            song = command.replace("play", "")
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)
        elif "who is" in command:
            person = command.replace("who is", "")
            info = wikipedia.summary(person, sentences=2)
            speak(info)
        elif "stop" in command or "exit" in command:
            speak("Goodbye!")
            break

jarvis()

