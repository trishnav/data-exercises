"""Ask a real model all 42 questions and save the answers, so that you can mark them by hand.

python check_answers.py          uses Gemini, with the key in GEMINI_API_KEY
python check_answers.py --local  uses Ollama on this computer
"""
import os
import sys
import time

import pandas as pd

from assistant.answers import answer_question
from assistant.chunks import HANDBOOK, load_chunks
from assistant.model import ask, ask_local
from assistant.search import Search


def run(questions, search, ask_model, wait=0):
    rows = []
    for row in questions.itertuples():
        result = answer_question(row.question, search.find(row.question), ask_model)
        rows.append({
            "question_id": row.question_id, "question": row.question, "right_page": row.page,
            "right_answer": row.short_answer, **result, "correct (yes or no)": "",
        })
        time.sleep(wait)
    return pd.DataFrame(rows)


def report(answers):
    covered = answers["right_page"].notna()
    refused = answers["page"].isna()
    return {
        "covered": int(covered.sum()),
        "answered": int((covered & ~refused).sum()),
        "with the right page": int((covered & (answers["page"] == answers["right_page"])).sum()),
        "not covered": int((~covered).sum()),
        "refused": int((~covered & refused).sum()),
    }


if __name__ == "__main__":
    if "--local" in sys.argv:
        ask_model, wait = ask_local, 0
    else:
        key = os.environ["GEMINI_API_KEY"]
        ask_model, wait = lambda prompt: ask(prompt, key), 6
    answers = run(pd.read_csv(HANDBOOK / "questions.csv"), Search(load_chunks()), ask_model, wait)
    answers.to_csv("answers.csv", index=False)
    print(report(answers))
    print("Now open answers.csv and fill in the last column.")
