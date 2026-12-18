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


topic = input("Enter a topic: ")

outline = ask_ollama("Create a short article outline about " + topic)
print("\n1. Outline:")
print(outline)

article = ask_ollama("Write a short article using this outline:\n" + outline)
print("\n2. Article:")
print(article)

final_article = ask_ollama("Fix the grammar and make this article easier to read:\n" + article)
print("\n3. Improved article:")
print(final_article)
