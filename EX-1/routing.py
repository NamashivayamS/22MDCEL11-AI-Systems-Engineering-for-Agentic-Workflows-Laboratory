import requests



def ask_ollama(prompt):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    reply = requests.post(url, json=data, timeout=180)
    reply.raise_for_status()
    return reply.json()["response"]


question = input("Enter your question: ")

prompt = "Classify this question. Reply with only MATH, CODING or GENERAL.\n"
category = ask_ollama(prompt + question).strip().upper()
print("\nCategory:", category)

if category == "MATH":
    answer = ask_ollama("Solve this step by step:\n" + question)
elif category == "CODING":
    answer = ask_ollama("Write code and explain it:\n" + question)
else:
    answer = ask_ollama("Answer this question clearly:\n" + question)

print("\nAnswer:")
print(answer)
