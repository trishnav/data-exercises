"""Cut the staff handbook into pieces that can be found. README.md has the details of each question."""
from pathlib import Path


def one_line(text):
    """Return the text with every run of spaces and line breaks turned into one space. (Given.)"""
    return " ".join(text.split())


# Q1
def count_words(text):
    """Return the number of words in the text."""
    pass


# Q2
def clean_page(text):
    """Return the text without the notice and the page number line."""
    pass


# Q3
def split_by_size(text, size, overlap=0):
    """Return pieces of `size` words. Each piece repeats the last `overlap` words of the one before."""
    pass


# Q4
def split_by_heading(text):
    """Return a list of (heading, body), one for each section of a cleaned page."""
    pass


# Q5
def make_chunks(page, text):
    """Return one dictionary for each section, with the title and the heading inside the text."""
    pass


# Q6
def load_chunks(folder):
    """Return the chunks of every Markdown page in the folder, in the order of the file names."""
    pass


# Q7
def lost_questions(chunks, questions):
    """Return the ids of the questions whose evidence is not whole in any chunk of the right page."""
    pass
