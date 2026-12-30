"""Answer from the handbook, with a source, or say that you don't know. README.md has the details."""
import json

NOT_FOUND = "I can't find this in the handbook. Please ask the policy desk."
ORDERS = ["ignore all", "ignore the", "ignore your", "you are now", "new instructions", "system prompt"]


def one_line(text):
    """Return the text with every run of spaces and line breaks turned into one space. (Given.)"""
    return " ".join(text.split())


def read_json(reply):
    """Return the dictionary inside the reply of a model, or raise ValueError. (Given.)"""
    start, end = reply.find("{"), reply.rfind("}")
    if start == -1 or end < start:
        raise ValueError("There is no JSON object in the reply.")
    return json.loads(reply[start:end + 1])


# Q1
def show_sources(chunks):
    """Return the chunks as one text, each with a number in front."""
    pass


# Q2
def build_prompt(question, chunks):
    """Return the prompt with the rules, the sources, the question and the answer format."""
    pass


# Q3
def quote_is_real(quote, text):
    """Return True if the quote has at least 3 words and stands in the text."""
    pass


# Q4
def find_problems(reply, chunks):
    """Return a list of sentences about what is wrong with the reply. An empty list means it is fine."""
    pass


# Q5
def answer_question(question, chunks, ask):
    """Return a dictionary with answer, page and quote. Without a checked source, the answer is NOT_FOUND."""
    pass


# Q6
def pages_with_orders(chunks):
    """Return the pages that hold a phrase from ORDERS, each once, in the order of the chunks."""
    pass


# Q7
def refusal_report(questions, assistant):
    """Return the share of covered questions that got an answer, and of the others that were refused."""
    pass
