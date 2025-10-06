import tkinter as tk
from tkinter import scrolledtext
import time
import datetime
import threading
import random

# ==== CHATBOT RESPONSES ====
responses = {
    "greetings": [
        "Hey there! 👋", "Hello! How’s your day going?", "Hi! 😊", "Hiya! 😄", "Hello, friend! 🌟",
        "Yo! What's up?", "Hey! How's everything?", "Greetings! 😎", "Hi hi! How's life?", "Hello there!"
    ],
    "good_mood": [
        "Good to hear! 😊", "Glad you’re doing well!", "That’s nice! What are you up to today?",
        "Awesome! Keep it up! 💪", "Yay! That makes me happy! 😄", "Fantastic! Let's make today great!"
    ],
    "ask_how_are_you": [
        "I'm doing great — thanks for asking! How about you?", "Feeling fantastic! How about yourself?",
        "I'm fine, thanks! How's your day going?", "Doing well! How about you? 😄"
    ],
    "thanks": [
        "You’re welcome! 😄", "No problem! 👍", "Anytime! 😊", "Glad I could help! 🌟",
        "No worries! 😎", "Always happy to assist! 🤖"
    ],
    "bye": [
        "Goodbye! Have a great day 👋", "See you later! Take care! 🌸",
        "Bye! Don’t be a stranger! 😄", "Catch you later! 👋", "Take care! 🌟"
    ],
    "jokes": [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
        "Why did the computer show up late? It had a hard drive! 💻",
        "I told my computer I needed a break, and it said ‘No problem — I’ll go to sleep.’ 😴",
        "Why do Java developers wear glasses? Because they don't see sharp! 😎",
        "Why was the computer cold? It left its Windows open! 🪟"
    ],
    "creator": [
        "I was created by David using Python 🐍", "David made me! 😎", "Your friendly Python bot, made by David!"
    ],
    "time": [
        lambda: f"The current time is {time.strftime('%I:%M %p')} ⏰"
    ],
    "date": [
        lambda: f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')} 📅"
    ],
    "weather": [
        "I can’t access live weather yet, but it looks like a great day to code! ☀️",
        "Weather apps are fun, but I'm stuck inside your code! 😄"
    ],
    "motivation": [
        "Keep going — every line of code gets you closer to your dream! 💪",
        "Don’t watch the clock, do what it does — keep moving. ⏳",
        "Success is built on small steps, not giant leaps. 🚀",
        "You got this! Every challenge is a new opportunity! 🌟",
        "Believe in yourself — you're doing amazing! 💫"
    ],
    "fallback": [
        "Hmm... I’m not sure about that yet, but I’ll learn someday!",
        "Interesting... tell me more about that!", "That’s cool! Let’s talk more about it 😄",
        "Wow! I don’t know about that, but I’d love to hear your thoughts!",
        "I might need to Google that someday 😅", "You have my attention! Tell me more!"
    ]
}

# ==== RESPONSE LOGIC ====
keywords = {
    "greetings": ["hello", "hi", "hey", "hiya", "sup", "greetings"],
    "good_mood": ["good", "fine", "great", "okay", "ok", "fantastic", "awesome", "amazing"],
    "ask_how_are_you": ["how are you", "how’s it going", "how do you feel", "what's up"],
    "thanks": ["thanks", "thank you", "thx", "ty"],
    "bye": ["bye", "goodbye", "see you", "cya"],
    "jokes": ["joke", "funny", "make me laugh", "humor"],
    "creator": ["creator", "made you", "who made you"],
    "time": ["time", "current time", "what time"],
    "date": ["date", "day", "what day", "today"],
    "weather": ["weather", "temperature", "sunny", "rain", "forecast"],
    "motivation": ["motivate", "motivation", "encourage", "inspire"]
}

def get_response(user_input):
    user_input = user_input.lower()
    for category, keys in keywords.items():
        if any(k in user_input for k in keys):
            choice = random.choice(responses[category])
            return choice() if callable(choice) else choice
    # fallback
    return random.choice(responses["fallback"])

# ==== TYPING EFFECT ====
def type_response(response):
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, "DavBot: ", "botname")
    for char in response:
        chat_display.insert(tk.END, char)
        chat_display.update()
        time.sleep(0.02)
    chat_display.insert(tk.END, "\n\n")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)

# ==== APP WINDOW ====
root = tk.Tk()
root.title("DavBot - AI Chat Assistant")
root.geometry("500x550")
root.resizable(False, False)
root.configure(bg="#101820")

# ==== CHAT DISPLAY ====
chat_display = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, font=("Segoe UI", 11),
    bg="#1a1f29", fg="#e0e0e0", relief="flat",
    insertbackground="white", padx=12, pady=12
)
chat_display.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)
chat_display.config(state=tk.DISABLED)

# ==== TAG STYLES ====
chat_display.tag_config("botname", foreground="#00ffc6", font=("Segoe UI", 11, "bold"))
chat_display.tag_config("user", foreground="#63a4ff", font=("Segoe UI", 11, "bold"))

# ==== INPUT FRAME ====
entry_frame = tk.Frame(root, bg="#101820")
entry_frame.pack(padx=15, pady=(0, 15), fill=tk.X)

user_input = tk.Entry(
    entry_frame, font=("Segoe UI", 12),
    bg="#252b36", fg="#e8e8e8",
    relief="flat", insertbackground="#00ffc6"
)
user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 10))

# ==== SEND FUNCTION ====
def send_message(event=None):
    msg = user_input.get().strip()
    if msg == "":
        return

    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, f"You: {msg}\n", "user")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)

    user_input.delete(0, tk.END)

    response = get_response(msg)
    threading.Thread(target=type_response, args=(response,), daemon=True).start()

# ==== SEND BUTTON ====
send_btn = tk.Button(
    entry_frame, text="Send",
    bg="#00ffc6", fg="#101820",
    font=("Segoe UI", 11, "bold"),
    activebackground="#00d8ae", activeforeground="#000",
    relief="flat", padx=18, pady=6, cursor="hand2",
    command=send_message
)
send_btn.pack(side=tk.RIGHT)

def on_enter(e): send_btn.config(bg="#00e6b5")
def on_leave(e): send_btn.config(bg="#00ffc6")
send_btn.bind("<Enter>", on_enter)
send_btn.bind("<Leave>", on_leave)

user_input.bind("<Return>", send_message)

# ==== INITIAL CONVERSATION ====
def start_intro():
    time.sleep(0.5)
    type_response("Hi there! I'm DavBot 🤖 — made by David using Python.")
    time.sleep(0.8)
    type_response("How are you today?")

threading.Thread(target=start_intro, daemon=True).start()

# ==== RUN ====
root.mainloop()
