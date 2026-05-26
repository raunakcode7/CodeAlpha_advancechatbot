# ================================
# ADVANCED AI CHATBOT IN PYTHON
# ================================

import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import time
import threading

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Advanced AI Chatbot")
root.geometry("700x600")
root.config(bg="#1e1e1e")

# ---------------- CHAT AREA ----------------

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white",
    insertbackground="white"
)

chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state='disabled')

# ---------------- ENTRY BOX ----------------

user_input = tk.Entry(
    root,
    font=("Arial", 14),
    bg="#3c3f41",
    fg="white",
    insertbackground="white"
)

user_input.pack(padx=10, pady=10, fill=tk.X)

# ---------------- FUNCTIONS ----------------

def save_chat(message):
    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(message + "\n")

def display_message(sender, message):
    chat_area.config(state='normal')
    chat_area.insert(tk.END, f"{sender}: {message}\n\n")
    chat_area.config(state='disabled')
    chat_area.yview(tk.END)

    save_chat(f"{sender}: {message}")

def bot_typing():
    chat_area.config(state='normal')
    chat_area.insert(tk.END, "Bot is typing...\n")
    chat_area.config(state='disabled')
    chat_area.yview(tk.END)

    time.sleep(1)

    chat_area.config(state='normal')
    chat_area.delete("end-2l", "end-1l")
    chat_area.config(state='disabled')

def get_bot_response(message):

    msg = message.lower()

    # Greetings
    if msg in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    # About chatbot
    elif "your name" in msg:
        return "I am an Advanced Python Chatbot."

    # Time
    elif "time" in msg:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"Current time is {current_time}"

    # Date
    elif "date" in msg:
        current_date = datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}"

    # Calculator
    elif "calculate" in msg:
        try:
            expression = msg.replace("calculate", "")
            result = eval(expression)
            return f"Result: {result}"
        except:
            return "Invalid calculation."

    # Motivation
    elif "motivate" in msg:
        return "Believe in yourself. You can do amazing things!"

    # Internship
    elif "internship" in msg:
        return "Keep improving your projects and GitHub profile."

    # Joke
    elif "joke" in msg:
        return "Why do programmers hate bugs? Because they take too much debugging!"

    # Exit
    elif msg == "bye":
        return "Goodbye! Have a nice day."

    # Default reply
    else:
        return "Sorry, I didn't understand that."

# ---------------- SEND MESSAGE ----------------

def send_message():

    message = user_input.get()

    if message.strip() == "":
        return

    display_message("You", message)

    user_input.delete(0, tk.END)

    def bot_reply():
        bot_typing()
        response = get_bot_response(message)
        display_message("Bot", response)

    threading.Thread(target=bot_reply).start()

# ---------------- BUTTONS ----------------

send_button = tk.Button(
    root,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#007acc",
    fg="white",
    command=send_message
)

send_button.pack(pady=5)

# Clear chat function
def clear_chat():
    chat_area.config(state='normal')
    chat_area.delete(1.0, tk.END)
    chat_area.config(state='disabled')

clear_button = tk.Button(
    root,
    text="Clear Chat",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    command=clear_chat
)

clear_button.pack(pady=5)

# Enter key support
root.bind('<Return>', lambda event: send_message())

# Welcome message
display_message("Bot", "Hello! I am your Advanced AI Chatbot.")

# ---------------- RUN APP ----------------

root.mainloop()