"""Send a prompt to Gemini or to Ollama and return the text of the reply."""
import time

import requests

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_MODEL = "gemini-3.8-flash"
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:1b"


def ask(prompt, key, tries=3):
    for attempt in range(tries):
        response = requests.post(
            GEMINI_URL,
            headers={"x-goog-api-key": key},
            json={"model": GEMINI_MODEL, "input": prompt, "store": False},
            timeout=60,
        )
        busy = response.status_code == 429 or response.status_code >= 500
        if not busy or attempt == tries - 1:
            break
        time.sleep(2**attempt)
    response.raise_for_status()
    texts = [
        part["text"]
        for step in response.json().get("steps", []) if step.get("type") == "model_output"
        for part in step.get("content", []) if part.get("type") == "text"
    ]
    return "".join(texts)


def ask_local(prompt):
    response = requests.post(
        OLLAMA_URL, json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False}, timeout=300
    )
    response.raise_for_status()
    return response.json()["response"]
