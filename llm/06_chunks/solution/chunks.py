"""Cut the staff handbook into pieces that can be found. README.md has the details of each question."""
from pathlib import Path


def one_line(text):
    """Return the text with every run of spaces and line breaks turned into one space. (Given.)"""
    return " ".join(text.split())


# Q1
def count_words(text):
    """Return the number of words in the text."""
    return len(text.split())


# Q2
def clean_page(text):
    """Return the text without the notice and the page number line."""
    lines = [line for line in text.splitlines() if not line.startswith((">", "Page LH-"))]
    return "\n".join(lines).strip()


# Q3
def split_by_size(text, size, overlap=0):
    """Return pieces of `size` words. Each piece repeats the last `overlap` words of the one before."""
    if overlap >= size:
        raise ValueError("The overlap must be smaller than the size.")
    words = text.split()
    pieces = []
    for start in range(0, len(words), size - overlap):
        pieces.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return pieces


# Q4
def split_by_heading(text):
    """Return a list of (heading, body), one for each section of a cleaned page."""
    sections = []
    heading, body = "", []
    for line in text.splitlines() + ["## "]:
        if line.startswith("## "):
            if "\n".join(body).strip():
                sections.append((heading, "\n".join(body).strip()))
            heading, body = line[3:].strip(), []
        elif not line.startswith("# "):
            body.append(line)
    return sections


# Q5
def make_chunks(page, text):
    """Return one dictionary for each section, with the title and the heading inside the text."""
    text = clean_page(text)
    title = text.splitlines()[0].removeprefix("# ").strip()
    chunks = []
    for number, (heading, body) in enumerate(split_by_heading(text)):
        first_line = f"{title} > {heading}" if heading else title
        chunks.append({"id": f"{page}#{number}", "page": page, "heading": heading, "text": f"{first_line}\n{body}"})
    return chunks


# Q6
def load_chunks(folder):
    """Return the chunks of every Markdown page in the folder, in the order of the file names."""
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        chunks += make_chunks(path.stem, path.read_text(encoding="utf-8"))
    return chunks


# Q7
def lost_questions(chunks, questions):
    """Return the ids of the questions whose evidence is not whole in any chunk of the right page."""
    lost = []
    for row in questions[questions["page"].notna()].itertuples():
        texts = [one_line(chunk["text"]) for chunk in chunks if chunk["page"] == row.page]
        if not any(one_line(row.evidence) in text for text in texts):
            lost.append(row.question_id)
    return lost
