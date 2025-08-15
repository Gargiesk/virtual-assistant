import speech_recognition as sr           # For speech-to-text conversion
import pyttsx3                            # For text-to-speech output
import tkinter as tk                      # For GUI window
from tkinter import scrolledtext          # For scrollable text area

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Speak out the given text using pyttsx3."""
    engine.say(text)                      # Queue the text to be spoken
    engine.runAndWait()                   # Process and speak the text

def recognize_speech():
    """Listen to user's speech and convert it to text."""
    recognizer = sr.Recognizer()          # Create a Recognizer object
    with sr.Microphone() as source:       # Use the default microphone as input
        status_label.config(text="Listening...")   # Update status in GUI
        window.update()                   # Refresh GUI
        audio = recognizer.listen(source) # Listen for speech
        status_label.config(text="Recognizing...")
        window.update()
        try:
            query = recognizer.recognize_google(audio)  # Convert speech to text
            output_box.insert(tk.END, f"You said: {query}\n")  # Show user input
            status_label.config(text="Ready")
            window.update()
            respond(query)                # Respond to the user's query
        except sr.UnknownValueError:
            output_box.insert(tk.END, "Sorry, I could not understand.\n")
            status_label.config(text="Ready")
        except sr.RequestError:
            output_box.insert(tk.END, "Could not request results.\n")
            status_label.config(text="Ready")

def respond(query):
    """Respond to basic queries."""
    query = query.lower()                 # Convert query to lowercase
    if "hello" in query:
        response = "Hello! How can I help you today?"
    elif "your name" in query:
        response = "I am your virtual assistant."
    elif "time" in query:
        from datetime import datetime
        response = f"The current time is {datetime.now().strftime('%H:%M:%S')}"
    else:
        response = "Sorry, I can only answer simple questions."
    output_box.insert(tk.END, f"Assistant: {response}\n")  # Show assistant's response
    speak(response)                       # Speak the response

# Create the main GUI window
window = tk.Tk()
window.title("Virtual Assistant (Speech Recognition)")  # Window title
window.geometry("500x400")                             # Window size
window.resizable(False, False)                         # Fixed size

# Title label at the top
title_label = tk.Label(window, text="Virtual Assistant", font=("Arial", 18, "bold"))
title_label.pack(pady=10)


# Button to start listening for speech
listen_button = tk.Button(window, text="Speak", font=("Arial", 14), bg="#6366f1", fg="white", command=recognize_speech)
listen_button.pack(pady=10)

# Output box to show conversation history
output_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
output_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Status label to show current state (Ready, Listening, Recognizing)
status_label = tk.Label(window, text="Ready", font=("Arial", 12), fg="green")
status_label.pack(pady=5)



# Start the GUI event loop
window.mainloop()

# ---------------------------
# Project: Virtual Assistant (Speech Recognition) with Python GUI
# - Uses Tkinter for the interface.
# - Press "Speak" and talk; your speech is converted to text.
# - The assistant responds to simple queries and speaks the response.
# - All conversation is shown in the output box.
# - Great for showcasing Python, speech recognition, and GUI skills on