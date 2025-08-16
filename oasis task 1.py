import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 190)

def talk(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice, language="en-in")
            command = command.lower()
            print(f"The command you said: {command}")
            return command
    except:
        return ""

def run_assistant():
    command = take_command()

    if "hello" in command:
        talk("Hello! How do you want me to help you")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        talk(f"The time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime("%B %d, %Y")
        talk(f"Today's date is {date}")

    elif "play" in command:
        song = command.replace("play", "").strip()
        talk(f"Playing {song} on YouTube")
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")

    elif "search" in command:
        query = command.replace("search", "").strip()
        talk(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    elif "exit" in command or "stop" in command:
        talk("Tata and thanks for using me")
        exit()

    else:
        talk("Sorry, I can't understand what you are saying. Please repeat it again.")

while True:
    run_assistant()
