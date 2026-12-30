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
    pass


# Q2
def read_env(text):
    """Return a dictionary from the text of a .env file."""
    pass


# Q3
def get_key(settings, name="GEMINI_API_KEY"):
    """Return the key from the dictionary settings, or stop with a clear message."""
    pass


# Q4
def read_text(answer):
    """Return the text of a Gemini answer, which arrives as a dictionary."""
    pass


# Q5
def ask(prompt, key, post=requests.post):
    """Send the prompt to Gemini and return the text of the answer."""
    pass


# Q6
def ask_local(prompt, post=requests.post):
    """Send the prompt to Ollama on this computer and return the text of the answer."""
    pass


# Q7
def worth_retrying(error):
    """Return True if the same call may work a little later."""
    pass


# Q8
def with_retries(call, tries=3, sleep=time.sleep):
    """Run call() up to `tries` times. Wait 1, 2, 4... seconds between tries."""
    pass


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
