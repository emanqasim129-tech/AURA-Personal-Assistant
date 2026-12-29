# AURA – Personal Assistant

#### Video Demo: <https://youtu.be/OZCiUEsmOfM>

#### Description:

AURA (Personal Assistant) is a Python-based voice-controlled personal assistant developed as my final project for Harvard's CS50 Introduction to Programming with Python (CS50P) course. The main purpose of this project is to create a simple and interactive assistant that can understand voice commands and perform different everyday tasks.

AURA allows users to interact with the computer using voice commands. If the microphone cannot recognize a command or speech recognition is unavailable, the user can enter the command manually through the keyboard. This makes the assistant more flexible and user-friendly.

## Features

AURA includes several useful features:

**1. Voice Interaction:**

AURA uses the SpeechRecognition library to receive voice commands through a microphone. It uses Google's speech recognition service to convert speech into text. The pyttsx3 library allows AURA to respond verbally to the user.

**2. Greeting System:**

AURA automatically greets the user according to the current time. It provides Good Morning, Good Afternoon, or Good Evening greetings.

**3. Time and Date:**

Users can ask AURA for the current time and date. The assistant retrieves this information using Python's datetime module.

**4. Task Manager:**

AURA includes a task management system that allows users to add, view, and delete tasks. Tasks are stored in a text file named `tasks.txt`, so they remain available even after the program is closed and restarted.

**5. Calculator:**

The calculator performs basic mathematical operations, including addition, subtraction, multiplication, and division. It supports both numerical values and common spoken number words. It also handles invalid numbers and division-by-zero errors.

**6. Motivation System:**

AURA can provide random motivational messages to encourage users and make the interaction more interesting. The random module is used to select messages.

**7. Wikipedia Search:**

Users can ask questions about different topics, such as Python and Artificial Intelligence. AURA searches Wikipedia through its API and provides a short summary of the requested topic. The requests library is used to communicate with the API.

**8. Website and Music Control:**

AURA can open YouTube, Google, Stack Overflow, and Spotify. It can also search for and play requested songs on YouTube using the pywhatkit library.

**9. Visual Interface:**

The pyfiglet library is used to display an attractive ASCII banner. The cowsay and emoji libraries add a friendly robot greeting when the program starts.

## Project Files

The project contains the following files:

- `project.py`: The main Python file containing the complete implementation of AURA, including voice interaction, task management, calculator, Wikipedia search, website control, and other features.
- `test_project.py`: Contains pytest test functions to verify important custom functions and check that they produce the expected results.
- `requirements.txt`: Contains the external Python libraries required to run the project.
- `tasks.txt`: Stores user tasks permanently. This file is automatically created when tasks are saved.

## Technologies and Libraries

This project is implemented using Python 3 and the following libraries:

- `math`: Used for mathematical calculations and checking finite numbers.
- `pyttsx3`: Used for text-to-speech functionality.
- `datetime`: Used to retrieve the current date and time.
- `SpeechRecognition`: Used to recognize voice commands.
- `webbrowser`: Used to open websites.
- `os`: Used to interact with the operating system and launch applications.
- `random`: Used to select motivational messages.
- `pywhatkit`: Used to play songs on YouTube.
- `requests`: Used to access the Wikipedia API.
- `pyfiglet`: Used to create the ASCII banner.
- `cowsay`: Used to display a robot greeting.
- `emoji`: Used to display emojis in the terminal.

## Installation and Execution

To run this project, Python 3 must be installed on your computer.

First, install the required libraries using:

```bash
pip install -r requirements.txt
```

Then, execute the project using:

```bash
python project.py
```

To run the automated tests, use:

```bash
pytest test_project.py
```

## Design Decisions

While developing AURA, I decided to use separate functions for different features to make the code easier to understand, maintain, and test.

For example, the calculator uses separate functions for parsing numbers, normalizing operators, and performing calculations. This makes it easier to test each part independently.

I also used a text file to store tasks instead of keeping them only in memory. This allows users to access their saved tasks whenever they restart the assistant.

Another important design decision was adding keyboard input as a fallback when voice recognition fails. This ensures that users can continue interacting with AURA even when microphone input is unavailable or unclear.

## Conclusion

Developing AURA helped me apply the Python concepts and programming skills I learned throughout CS50P. During this project, I worked with functions, modules, exception handling, file handling, APIs, external libraries, and automated testing using pytest.

This project also helped me understand how different Python libraries can work together to create a practical application. AURA represents my learning journey and practical experience in Python programming.