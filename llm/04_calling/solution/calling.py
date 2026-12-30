"""Call a language model from Python. README.md has the details of each question."""
import os
import sys
import time

import requests

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
GEMINI_MODEL = "gemini-3.8-flash"
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:1b"


# Q1
def cost(tokens_in, tokens_out, price_in, price_out):
    """Return the cost of one call. The prices are for one million tokens."""
    return (tokens_in * price_in + tokens_out * price_out) / 1_000_000


# Q2
def read_env(text):
    """Return a dictionary from the text of a .env file."""
    values = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        name, value = line.split("=", 1)
        values[name.strip()] = value.strip().strip("\"'")
    return values


# Q3
def get_key(settings, name="GEMINI_API_KEY"):
    """Return the key from the dictionary settings, or stop with a clear message."""
    key = settings.get(name, "")
    if not key:
        raise RuntimeError(f"No {name} found. Put it in the file .env, and never in the code.")
    return key


# Q4
def read_text(answer):
    """Return the text of a Gemini answer, which arrives as a dictionary."""
    parts = []
    for step in answer.get("steps", []):
        if step.get("type") == "model_output":
            for part in step.get("content", []):
                if part.get("type") == "text":
                    parts.append(part["text"])
    if not parts:
        raise ValueError("The model sent no text.")
    return "".join(parts)


# Q5
def ask(prompt, key, post=requests.post):
    """Send the prompt to Gemini and return the text of the answer."""
    response = post(
        GEMINI_URL,
        headers={"x-goog-api-key": key},
        json={"model": GEMINI_MODEL, "input": prompt, "store": False},
        timeout=60,
    )
    response.raise_for_status()
    return read_text(response.json())


# Q6
def ask_local(prompt, post=requests.post):
    """Send the prompt to Ollama on this computer and return the text of the answer."""
    response = post(
        OLLAMA_URL,
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=300,
    )
    response.raise_for_status()
    return response.json()["response"]


# Q7
def worth_retrying(error):
    """Return True if the same call may work a little later."""
    if isinstance(error, requests.HTTPError):
        code = error.response.status_code
        return code in (408, 429) or code >= 500
    return isinstance(error, (requests.Timeout, requests.ConnectionError))


# Q8
def with_retries(call, tries=3, sleep=time.sleep):
    """Run call() up to `tries` times. Wait 1, 2, 4... seconds between tries."""
    for attempt in range(tries):
        try:
            return call()
        except requests.RequestException as error:
            if attempt == tries - 1 or not worth_retrying(error):
                raise
            sleep(2**attempt)


if __name__ == "__main__":
    # Your real call. Run it from the main folder of the repository:
    #   python llm/04_calling/calling.py "What is an EMI?"
    #   python llm/04_calling/calling.py --local "What is an EMI?"
    question = sys.argv[-1]
    if "--local" in sys.argv:
        print(ask_local(question))
    else:
        settings = dict(os.environ)
        if os.path.exists(".env"):
            with open(".env", encoding="utf-8") as file:
                settings.update(read_env(file.read()))
        my_key = get_key(settings)
        print(with_retries(lambda: ask(question, my_key)))
