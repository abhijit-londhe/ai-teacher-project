import requests
import tkinter as tk
import time
import random

# 🧠 MEMORY SYSTEM
memory = {
    "total_questions": 0,
    "weak_topics": {}
}

def update_memory(question):
    memory["total_questions"] += 1

    if "+" in question:
        topic = "addition"
    elif "-" in question:
        topic = "subtraction"
    elif "*" in question:
        topic = "multiplication"
    elif "/" in question:
        topic = "division"
    else:
        topic = "general"

    memory["weak_topics"][topic] = memory["weak_topics"].get(topic, 0) + 1

def get_weak_topic():
    if not memory["weak_topics"]:
        return "general"
    return max(memory["weak_topics"], key=memory["weak_topics"].get)

# 😄 Emotion system
def get_emotion():
    if memory["total_questions"] < 3:
        return "friendly 😊"
    elif memory["total_questions"] < 6:
        return "calm 🙂"
    else:
        return "slightly strict 😐"

# 🎭 Style variation
styles = [
    "Explain casually like a friend",
    "Explain like a teacher",
    "Explain in fun way",
    "Explain very short like Twitter",
    "Explain clearly in 2-3 lines"
]

# 🐦 Convert answer → Tweet
def generate_tweet(answer):
    tweet = answer.strip()

    if len(tweet) > 250:
        tweet = tweet[:250] + "..."

    tweet += "\n\n#ClassifiedHack #AI #EdTech @pyvax @synthesis_md"
    return tweet

def ask_ai():
    question = entry.get()

    if question.strip() == "":
        output.config(text="⚠️ Please enter a question")
        return

    update_memory(question)

    emotion = get_emotion()
    style = random.choice(styles)
    weak_topic = get_weak_topic()
    random_seed = random.randint(1, 100000)

    output.config(text="Thinking... 🤔")
    root.update()
    time.sleep(1)

    url = "http://localhost:11434/api/generate"

    prompt = f"""
You are a smart human teacher.

RULES:
- Answer like human
- Keep it short (2-3 lines)
- Make it suitable for Twitter post
- Do NOT repeat same style
- Be natural

Emotion: {emotion}
Style: {style}
Weak topic: {weak_topic}
Random seed: {random_seed}

Question: {question}
"""

    data = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.9,
            "top_p": 0.9,
            "repeat_penalty": 1.2
        }
    }

    try:
        response = requests.post(url, json=data)
        result = response.json()
        answer = result["response"]

        tweet = generate_tweet(answer)

        output.config(text=tweet)

    except Exception as e:
        output.config(text="Error: " + str(e))


# 📋 Copy button
def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(output.cget("text"))


# 🖥️ GUI
root = tk.Tk()
root.title("AI Teacher Agent 🧠 → Twitter Bot 🐦")
root.geometry("700x500")

title = tk.Label(root, text="AI Teacher Agent", font=("Arial", 18, "bold"))
title.pack(pady=10)

entry = tk.Entry(root, width=70)
entry.pack(pady=10)

btn = tk.Button(root, text="Generate Tweet", command=ask_ai)
btn.pack(pady=10)

output = tk.Label(root, text="", wraplength=650, justify="left", bg="#f5f5f5", padx=10, pady=10)
output.pack(pady=20, fill="both", expand=True)

copy_btn = tk.Button(root, text="Copy Tweet", command=copy_to_clipboard)
copy_btn.pack(pady=10)

root.mainloop()
