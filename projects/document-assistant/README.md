# What does the rule say?

New staff at Luit Finance ask a colleague when they don't know a rule, and sometimes the colleague is wrong. This assistant answers from the 14 pages of the staff handbook, shows the page and the exact words, and says so when the handbook doesn't have the answer.

Luit Finance and its handbook are invented. This is a learning project, not lending advice.

## How well does the search work?

The test set has 34 questions that the handbook answers. A result counts only if it is from the right page and holds the words that carry the answer. Each version changes one thing.

| Version | Right chunk first | In the first 3 | Recall@3 | MRR |
|---|---|---|---|---|
| 1. Pieces of 200 words, by meaning | 20 | 24 | 0.71 | 0.67 |
| 2. One chunk per section, with its heading, by meaning | 20 | 30 | 0.88 | 0.75 |
| 3. The same chunks, by words | 18 | 27 | 0.79 | 0.67 |
| 4. The same chunks, both searches joined | 24 | 31 | 0.91 | 0.82 |

Cutting at the headings helped most. Joining the two searches added one question to the first three and put four more in first place. The set is small, so one question is worth 3 points. We chose the best version with the same 34 questions, so expect a slightly lower result on new ones.

## What was tested with a language model, and what was not

**No real language model was used to test this sample.** The tests use three fake ones:

| Fake model | What it does | Result on 42 questions |
|---|---|---|
| Perfect reader | Answers only if the right words are in the three chunks | 31 of 34 answered, 8 of 8 refused |
| Liar | Always invents a quote | Everything refused |
| Misreader | Always copies a real line, right or not | Nothing refused, also not the 8 it should refuse |

The first line shows the most that the search allows, and the second that an invented quote is stopped. The third shows the limit: a real quote can still be a wrong answer. How often a real model refuses honestly is not known here. Run `check_answers.py` with your own key and mark the answers by hand.

## Where it still fails

- "What is the minimum salary to get a loan?" The page says "lowest monthly income".
- "Do we have to say why somebody didn't get the loan?" The page says "rejection".
- "His mother answered. Can I tell her why I am calling?" The right section is fourth, and we send three.

Other limits: English only, and it knows only this handbook. Anyone who can edit a page can change the answers, so only the policy desk should.

## Run it

```bash
pip install -r requirements.txt
python evaluate.py
streamlit run app.py
```

The first run downloads the embedding model, about 80 MB. Without a key, the app shows the best sections and no written answer. For answers, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put a Gemini key in it. On Streamlit Community Cloud, paste the same line into the "Secrets" box of the app. Never commit the key. For the tests, run `pip install pytest` and `pytest tests`.

This sample reads the pages from `data/handbook` in this repository. In a repository of its own, put them in a folder `handbook`.

## How it works

| File | What it does |
|---|---|
| `assistant/chunks.py` | Cleans the pages and cuts them, by size or by heading |
| `assistant/search.py` | Stores the chunks in Chroma, searches by meaning and by words, joins both |
| `assistant/answers.py` | Builds the prompt, checks source and quote, refuses |
| `assistant/model.py` | Calls Gemini or Ollama |
| `evaluate.py` | Measures the four versions, writes `results.csv` |
| `check_answers.py` | Sends all 42 questions to a real model and saves the answers for marking |
| `app.py` | The Streamlit page, with at most 20 questions for each visit |
