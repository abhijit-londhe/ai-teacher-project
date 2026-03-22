import requests
import json

while True:
    question = input("Ask your question: ")

    url = "http://localhost:11434/api/generate"

    data = {
        "model": "llama3",
        "prompt": question,
        "stream": False
    }

    response = requests.post(url, json=data)

    result = response.json()

    print("\nAI Teacher:", result["response"])