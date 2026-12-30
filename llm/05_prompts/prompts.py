"""Build prompts and check the answers. README.md has the details of each question."""
import json

TEAMS = ["payments", "app", "documents"]


# Q1
def build_prompt(task, context, answer_format):
    """Return a prompt with three titled parts, separated by empty lines."""
    pass


# Q2
def show_examples(examples):
    """Return the text for a list of (message, answer) examples."""
    pass


# Q3
def wrap_message(text):
    """Put text between <message> and </message>, so that it can't close the tag itself."""
    pass


# Q4
def read_json(answer):
    """Return the dictionary inside the answer of a model, or raise ValueError."""
    pass


# Q5
def find_problems(data):
    """Return a list of sentences about what is wrong with data. An empty list means it is fine."""
    pass


# Q6
def sort_complaint(text, ask, tries=2):
    """Ask the model to sort a complaint. After `tries` bad answers, give it to a person."""
    pass


# Q7
def share_right(examples, ask):
    """Return the share of (text, team) examples that the model sends to the right team."""
    pass
