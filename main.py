import pyttsx3
from transformers import pipeline

# -----------------------------
# Voice setup
# -----------------------------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -----------------------------
# Load AI model
# -----------------------------
print("Loading AI Teacher model...")

generator = pipeline(
    "text-generation",
    model="gpt2",
    device=-1
)

print("AI Teacher Ready!\n")

# -----------------------------
# Teacher personality
# -----------------------------
system_prompt = """
You are a friendly and intelligent teacher.

Rules:
- Explain clearly
- Use simple language
- Give examples
- Encourage the student
- Speak like a real classroom teacher
"""

# -----------------------------
# Conversation memory
# -----------------------------
conversation = []

while True:

    question = input("Student: ")

    if question.lower() == "exit":
        print("Teacher: Goodbye!")
        speak("Goodbye")
        break

    conversation.append("Student: " + question)

    prompt = system_prompt + "\n" + "\n".join(conversation) + "\nTeacher:"

    result = generator(
        prompt,
        max_length=300,
        do_sample=True,
        temperature=0.7
    )

    answer = result[0]["generated_text"].replace(prompt, "")

    print("\nTeacher:", answer, "\n")

    speak(answer)

    conversation.append("Teacher: " + answer)