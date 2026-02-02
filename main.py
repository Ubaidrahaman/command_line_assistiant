from email.mime import audio
from logging.config import listen
import webbrowser as wb
from datetime import datetime
import time
import msvcrt
import os 
import pyaudio
import speech_recognition as sr
import random
import pyttsx3 
import threading
from google import genai 
import time
from dotenv import load_dotenv
load_dotenv()


# INTRO 

print("System > Hi, I am your Assistant.")
print("System > Type 'help' to see commands.")
print("System > Type 'exit' to quit.")
print("System > Type 'voice on' to enable voice commands.\n")

# RESPONSES 

greetings = [
    "Hello! How may I help you?",
    "Hi! Is there anything I can do for you?",
    "Hey! Let me know if you need anything.",
    "Hola! How may I help you?",
    "Bonjour! Is there anything I can do for you?",
    "Ciao!"
]

how_are_you = [
    "I'm functioning as expected!",
    "All systems operational!",
    "Doing great, thanks for asking!",
    "Running smoothly!",
    "Feeling binary today!"
]

thanks_responses = [
    "You're welcome!",
    "Anytime!",
    "Glad to help!",
    "My pleasure!",
    "Always here for you!"
]

# VOICE INPUT

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 System > Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio).lower()
    except:
        return ""
    

#AI Resopnse Animation

def type_print(text, delay=0.02):
    skip = False

    for char in text:
        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key == b'\r':  
                skip = True

        if skip:
            print(text[text.index(char):], end="", flush=True)
            break

        print(char, end="", flush=True)
        time.sleep(delay)

    print()  # 


#  STATE 
voice_mode = False
confirmation_flag = False
pending_question = ""

#  MAIN LOOP 

while True:

    # INPUT 
    if voice_mode:
        user_input = listen_command()
    else:
        user_input = input("You > ").lower()

    if not user_input:
        continue

    # CONFIRMATION MODE 
    if confirmation_flag:
        if user_input in ["yes", "y", "sure", "confirm"]:
            print("System > Asking AI...\n")
            client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=pending_question
            )

            type_print("AI > " + response.text)

            confirmation_flag = False
            pending_question = ""
            continue

        elif user_input in ["no", "n", "cancel"]:
            print("System > Command cancelled.")
            confirmation_flag = False
            pending_question = ""
            continue

        else:
            print("System > Please respond with 'yes' or 'no'.")
            continue

#NORMAL COMMANDS 

    if user_input == "exit":
        print("System > Goodbye!")
        break

    elif user_input == "help":
        print("""
Commands:
- open <name>         → open app or website
- time                → live clock
- date                → today's date
- voice on            → enable voice mode
- voice off           → disable voice mode
- help                → show commands
- exit                → quit
- Ai questions        → ask AI any question              
""")

    elif user_input == "voice on":
        voice_mode = True
        print("System > Voice mode enabled.")

    elif user_input == "voice off":
        voice_mode = False
        print("System > Voice mode disabled.")
    elif user_input.startswith("open"):
        parts = user_input.split()
        if len(parts) == 1:
            print("System > Open what?")
        else:
            target = parts[1]
            try:
                os.startfile(target)
            except:
                url = f"https://{target}.com"
                print("System > Opening", url)
                wb.open(url)

    elif user_input == "date":
        print("System > Today's date is:", datetime.now().date())

    elif user_input == "time":
        print("System > Live clock started. Press 'q' to stop.\n")
        while True:
            print("\rSystem > Current time:", datetime.now().strftime("%I:%M:%S %p"), end="")
            time.sleep(1)
            if msvcrt.kbhit() and msvcrt.getch().decode().lower() == "q":
                print("\nSystem > Clock stopped.\n")
                break

    elif user_input in ["hello", "hi", "hey"]:
        print("System > " + random.choice(greetings))

    elif user_input in ["how are you", "how are you doing"]:
        print("System > " +random.choice(how_are_you))

    elif user_input in ["thanks", "thank you", "thx"]:
        print("System > " + random.choice(thanks_responses))

    # CONFIRM AI 
    else:
        pending_question = user_input
        confirmation_flag = True
        print("System > I don't know that Yet. Do you want me to ask AI? (yes/no)")

    


