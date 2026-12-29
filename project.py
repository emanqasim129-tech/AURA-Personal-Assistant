import math
import pyttsx3
import datetime
import speech_recognition as sr
import webbrowser
import os
import random
import pywhatkit
import requests
from pyfiglet import Figlet
import cowsay
import emoji

# Aura Voice System

def speak(audio):
    print("Aura:", audio)
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    if voices:
        engine.setProperty('voice', voices[0].id)
    engine.say(str(audio))
    engine.runAndWait()
    engine.stop()
    
def voice_error():
    speak("I couldn't understand your voice. Please type your command.")
    
def takeCommand():
    # It takes microphone input from the user and returns string output

    r=sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold=1
            r.adjust_for_ambient_noise(source, duration=0.5) 
            audio=r.listen(source,timeout=5,phrase_time_limit=5)
            print("Recognizing...")
            command=r.recognize_google(audio, language='en-IN')
            command=command.lower().strip()
            print("You:", command)
            return command
    except sr.WaitTimeoutError:
        voice_error()
    except sr.UnknownValueError:
        voice_error()
    except sr.RequestError:
        voice_error()
    except Exception as e:
        print("Microphone or voice error:", e)
        voice_error()
    return input("Type your command: ").lower().strip()   

# Greeting

def greet():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")
    elif hour>=12 and hour<18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am Aura. Please tell me how may I help you?")

# Time and Date

def tell_time():
    return datetime.datetime.now().strftime("%I:%M %p")

def tell_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

# Task Manager

def add_task(tasks):
    speak("What task would you like to add?")
    task = takeCommand().strip()
    if not task:
        return "No task was added."
    tasks.append(task)
    save_tasks(tasks)
    return f"Task '{task}' has been added."


def view_tasks(tasks):
    if not tasks:
        return "You have no tasks."
    task_lines=[
        f"Task {i}: {task}"
        for i, task in enumerate(tasks, start=1)
    ]
    return "Here are your tasks. " + ". ".join(task_lines)

def save_tasks(tasks):
    with open("tasks.txt", "w",encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

def load_tasks():
    try:
        with open("tasks.txt","r", encoding="utf-8") as file:
            tasks=[line.strip() for line in file if line.strip()] # list comprehension to read tasks from file
            return tasks
    except FileNotFoundError:
        return []

def convert_num(text):
    number_words={
        "zero":0,
        "one":1,
        "two": 2, 
        "three": 3, 
        "four": 4, 
        "five": 5, 
        "six": 6, 
        "seven": 7, 
        "eight": 8, 
        "nine": 9, 
        "ten": 10
    }
    text=str(text).lower().strip()
    if text.isdigit():
        return int(text)
    return number_words.get(text)

def delete_task(tasks, task_number=None):
    if not tasks:
        return "You have no tasks to delete."
    if task_number is None:
        speak("Which task number would you like to delete?")
        task_number = takeCommand()
    number = convert_num(task_number)
    if number is None:
        return "Please provide a valid task number."
    task_index = number - 1
    if 0 <= task_index < len(tasks):
        removed_task = tasks.pop(task_index)
        save_tasks(tasks)
        return f"Task '{removed_task}' has been deleted."
    return "Invalid task number."

# Calculator

def parse_number(text):
    """Convert a spoken or typed number to int/float."""
    text = text.lower().strip()

    number_words = {
        "zero": 0,
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
        "ten": 10,
    }

    if text in number_words:
        return number_words[text]

    # Allow decimal numbers such as "5.5".
    try:
        number = float(text)
    except ValueError:
        raise ValueError("Please enter a valid number.") from None
    if not math.isfinite(number):
        raise ValueError("Please enter a finite number.")
    if number.is_integer():
        return int(number)

    return number


def normalize_operator(operator):
    """Accept common spoken operator names as well as symbols."""
    operator = operator.lower().strip()
    operator_names = {
        "plus": "+",
        "add": "+",
        "minus": "-",
        "subtract": "-",
        "times": "*",
        "multiply": "*",
        "multiplied by": "*",
        "divide": "/",
        "divided by": "/",
        "over": "/",
    }
    return operator_names.get(operator, operator)

def perform_calculation(num1, operator, num2):
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        return num1 / num2

    return "Error: Invalid operator."

def calculate():
    try:
        speak("Enter the first number.")
        num1 = parse_number(takeCommand())

        speak("Enter the operator, for example plus, minus, times, or divide.")
        operator = normalize_operator(takeCommand())

        speak("Enter the second number.")
        num2 = parse_number(takeCommand())

        result = perform_calculation(num1, operator, num2)
        return f"Result is: {result}"

    except ValueError:
        return "Please enter valid numbers."

# Motivition

def motivate():
    motivations = [
        "One difficult problem today can become an easy one tomorrow.",
        "Every line of code you write makes you a better programmer.",
        "Keep going. You are learning something new every day.",
        "Your progress matters, even when it feels slow.",
        "Don't compare your journey with someone else's."
    ]

    return random.choice(motivations)


def search_wikipedia(command):

    search_query = command.lower().strip()

    search_query = search_query.replace("wikipedia", "", 1).strip()

    prefixes = [
        "who is ",
        "what is ",
        "tell me about ",
        "search for ",
        "search ",
        "information about "
    ]

    for prefix in prefixes:
        if search_query.startswith(prefix):
            search_query = search_query[len(prefix):].strip()
            break

    if not search_query:
        return "Please tell me what you want to search."

    # Handle common ambiguous topics
    special_queries = {
        "python": "Python (programming language)",
        "ai": "Artificial intelligence"
    }

    search_query = special_queries.get(search_query, search_query)

    try:
        speak("Searching Wikipedia.")

        url = "https://en.wikipedia.org/w/api.php"

        # Search for the correct Wikipedia page
        params = {
            "action": "query",
            "format": "json",
            "list": "search",
            "srsearch": search_query,
            "srlimit": 5
        }

        response = requests.get(
            url,
            params=params,
            headers={"User-Agent": "AuraAssistant/1.0"},
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        results = data["query"]["search"]

        if not results:
            return "Sorry, no Wikipedia results were found."

        title = results[0]["title"]

        # Get summary of selected page
        summary_params = {
            "action": "query",
            "format": "json",
            "prop": "extracts",
            "exintro": True,
            "explaintext": True,
            "titles": title
        }

        response = requests.get(
            url,
            params=summary_params,
            headers={"User-Agent": "AuraAssistant/1.0"},
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        pages = data["query"]["pages"]
        page = next(iter(pages.values()))

        summary = page.get("extract", "")

        if not summary:
            return "No information found for this topic."

        sentences = summary.split(". ")
        summary = ". ".join(sentences[:3])

        return f"According to Wikipedia: {summary}"

    except requests.exceptions.RequestException as e:
        print("Wikipedia Network Error:", repr(e))
        return "Unable to connect to Wikipedia."

    except Exception as e:
        print("Wikipedia Error:", repr(e))
        return "Sorry, Wikipedia search failed."

def open_website(command):

    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    elif "open stackoverflow" in command:
        webbrowser.open("https://stackoverflow.com")
        return "Opening Stack Overflow."

    elif "play music" in command:
        webbrowser.open("https://open.spotify.com")
        return "Opening Spotify."
    elif command.startswith("play "):
        song = command.replace("play", "", 1).strip()
        if song:
            try:
                pywhatkit.playonyt(song)
                return f"Playing {song} on YouTube."
            except Exception as e:
                print("Music Error:", e)
                return "Sorry, I could not play the song."
        return "Please tell me the song name."

    elif 'open vs code' in command:
        try:
            codePath=r"C:\\Users\\DELL 1\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)
            return "Opening Visual Studio Code."
        except Exception as e:
            print("VS Code Error:", e)
            return "Sorry, I could not open Visual Studio Code."
    
    return "Website command not recognized."

def process_command(command, tasks):
    command = command.lower().strip()
    if command.startswith("aura"):
        command = command[4:].strip()
    if not command:
        return "I didn't hear anything."
    # Exit 
    if command in ("exit", "quit", "goodbye"):
        return "Goodbye! Have a great day."
    # Greeting
    if command in ("hello", "hi", "hey", "hello Aura", "hi aura"):
        return "Hello! How can I help you?"
    # Help
    elif command == "help":
        return (
            "I can help you with time, date, tasks, "
            "calculator, motivation, Wikipedia, websites, and more."
        )
    # About
    elif command in ("about", "about aura", "who are you"):
        return "I am AURA, your personal assistant."
    # Time
    elif "time" in command:
        return f"The current time is {tell_time()}."
    # Date
    elif "date" in command:
        return f"Today's date is {tell_date()}."
    # Add task
    elif command.startswith("add task"):
        task = command.replace("add task", "", 1).strip()

        if task:
            tasks.append(task)
            save_tasks(tasks)
            return f"Task added: {task}"
        return add_task(tasks)
    # Show tasks
    elif "show tasks" in command or "view tasks" in command or "my tasks" in command:
        return view_tasks(tasks)
   # Delete Task
    elif "delete task" in command:
        task_number = command.split("delete task", 1)[1].strip()
        if task_number:
           return delete_task(tasks, task_number)
        return delete_task(tasks)
    # Calculator

    elif "calculate" in command or command == "calculator":
        return calculate()

    # Motivation
    elif "motivate" in command or "motivation" in command:
        return motivate()
    elif (
        "open youtube" in command
        or "open google" in command
        or "open stackoverflow" in command
        or command.startswith("play ")
        or "play music" in command
        or "open vs code" in command
    ):
        return open_website(command)
    elif command.startswith(("who is ","what is ","tell me about ","information about ", "wikipedia")):
        return search_wikipedia(command)

    else:
        voice_error()
        typed_command = input("Type your command: ").lower().strip()

        if typed_command and typed_command != command:
            return process_command(typed_command, tasks)

        return "Sorry, I could not understand that command."

def display_Banner():

    width = 60
    figlet = Figlet(font="slant")

    print("=" * width)

    # Center AURA font
    text = figlet.renderText("AURA")

    for line in text.splitlines():
        print(line.center(width))

    # Center subtitle between two lines
    print("-" * width)
    print("Personal Assistant".center(width))
    print("=" * width)
    cowsay.cow(
        emoji.emojize(":robot:") +
        " Hello! I am AURA. Your personal assistant. "
    )

# ============================================
                   # MAIN
# ============================================

def main():
    display_Banner()
    tasks = load_tasks()
    greet()
    while True:
        command = takeCommand()
        if not command:
            continue
        response = process_command(command, tasks)
        speak(response)
        if response == "Goodbye! Have a great day.":
            break
if __name__ == "__main__":
    main()
    
