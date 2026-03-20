from brain import ask_ai
from memory import init_memory, save_conversation, save_note, get_notes
from coding_assistant import coding_help
from voice import listen, speak
from wake_word import wait_for_wake_word
from system_control import open_application, search_web
import webbrowser
import subprocess

# Initialize memory
init_memory()

print("===================================")
print("        Ellis AI Assistant")
print("===================================")
print("Say 'Bumblebee' to activate\n")

coding_keywords = [
    "code", "python", "bug", "error",
    "debug", "program", "algorithm",
    "sql", "api"
]

job_keywords = [
    "job", "jobs", "hiring",
    "career", "opening", "vacancy"
]

while True:

    # Wait for wake word
    wait_for_wake_word()

    speak("Yes, how can I help you?")

    user_input = listen()

    if not user_input:
        continue

    message = user_input.lower()

    print("You:", user_input)

    # --------------------------------
    # EXIT
    # --------------------------------
    if message in ["exit", "quit", "stop"]:
        speak("Goodbye")
        print("Ellis: Goodbye")
        break

    # --------------------------------
    # AI BRAIN (Handles tools, memory, coding)
    # --------------------------------
    response = ask_ai(user_input)

    print("Ellis:", response)
    speak(response)

    # Save all interactions to history
    save_conversation(user_input, response)

