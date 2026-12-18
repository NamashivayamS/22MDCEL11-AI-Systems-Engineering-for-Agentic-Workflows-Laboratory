import requests
from concurrent.futures import ThreadPoolExecutor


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


text = input("Enter text: ")

# Start all three tasks before waiting for the answers
with ThreadPoolExecutor(max_workers=3) as pool:
    summary = pool.submit(ask_ollama, "Summarize this briefly:\n" + text)
    sentiment = pool.submit(ask_ollama, "Is this positive, negative or neutral? Explain briefly.\n" + text)
    keywords = pool.submit(ask_ollama, "List the important keywords:\n" + text)

print("\nSummary:", summary.result())
print("\nSentiment:", sentiment.result())
print("\nKeywords:", keywords.result())
