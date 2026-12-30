"""Cut the handbook into chunks. A chunk is a dictionary with id, page, heading and text."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# In your own repository the pages are in handbook/. This sample uses the ones of data-exercises.
HANDBOOK = ROOT / "handbook" if (ROOT / "handbook").exists() else ROOT.parent.parent / "data" / "handbook"


def clean_page(text):
    lines = [line for line in text.splitlines() if not line.startswith((">", "Page LH-"))]
    return "\n".join(lines).strip()


def by_size(page, text, size=200):
    """The first version: pieces of 200 words, wherever that cuts."""
    words = clean_page(text).split()
    starts = range(0, len(words), size)
    return [
        {"id": f"{page}#{n}", "page": page, "heading": "", "text": " ".join(words[s:s + size])}
        for n, s in enumerate(starts)
    ]


def by_heading(page, text):
    """The better version: one chunk for each section, with the title and the heading in its text."""
    text = clean_page(text)
    title = text.splitlines()[0].removeprefix("# ").strip()
    chunks, heading, body = [], "", []
    for line in text.splitlines()[1:] + ["## "]:
        if line.startswith("## "):
            content = "\n".join(body).strip()
            if content:
                first_line = f"{title} > {heading}" if heading else title
                chunks.append({
                    "id": f"{page}#{len(chunks)}", "page": page,
                    "heading": heading, "text": f"{first_line}\n{content}",
                })
            heading, body = line[3:].strip(), []
        else:
            body.append(line)
    return chunks


def load_chunks(split=by_heading, folder=HANDBOOK):
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        chunks += split(path.stem, path.read_text(encoding="utf-8"))
    if not chunks:
        raise FileNotFoundError(f"No .md pages in {folder}")
    return chunks
