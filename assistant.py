#Basic Voice Assistant Code
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't understand. Please repeat.")
        return ""

def tell_time():
    now = datetime.datetime.now()
    speak(f"The time is {now.strftime('%H:%M:%S')}")

def tell_date():
    today = datetime.date.today()
    speak(f"Today's date is {today}")

def search_web(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    speak(f"Searching for {query}")

# Main loop
speak("Hello! I am your voice assistant.")

while True:
    command = listen()

    if "hello" in command:
        speak("Hello Mukund! How can I help you?")

    elif "time" in command:
        tell_time()

    elif "date" in command:
        tell_date()

    elif "search" in command:
        speak("What should I search for?")
        query = listen()
        if query:
            search_web(query)

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        break
    #Natural Language Understanding
    def get_intent(command):
    if "time" in command:
        return "time"
    elif "date" in command:
        return "date"
    elif "search" in command:
        return "search"
    elif "email" in command:
        return "email"
    return "unknown"
import smtplib
#Send Email via Voice
def send_email():
    sender = "your_email@gmail.com"
    password = "your_app_password"
    receiver = "receiver@gmail.com"

    speak("What should I say?")
    message = listen()

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, message)
        server.quit()
        speak("Email sent successfully")
    except:
        speak("Failed to send email")
        #Reminder System
        import time

def set_reminder(seconds):
    speak(f"Reminder set for {seconds} seconds")
    time.sleep(seconds)
    speak("Reminder time!")
    #Weather API (OpenWeatherMap)
    import requests

API_KEY = "your_api_key"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    data = requests.get(url).json()

    if data["cod"] != 200:
        speak("City not found")
        return

    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    speak(f"The temperature in {city} is {temp} degree Celsius with {desc}")
    #Answer Questions (Basic)
    import wikipedia

def answer_question(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except:
        speak("Sorry, I couldn't find an answer")
        
        {
  "open youtube": "https://youtube.com",
  "open google": "https://google.com"
}
        import json

with open("commands.json") as f:
    custom_commands = json.load(f)

def check_custom(command):
    for key in custom_commands:
        if key in command:
            webbrowser.open(custom_commands[key])
            speak(f"Opening {key}")