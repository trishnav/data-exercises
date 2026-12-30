# 09 Answers with sources

The search finds good chunks. Now a language model reads them and writes the answer. You make sure that nobody at Luit ever sees an answer without a source that you have checked.

The tests pass in a fake `ask` function, which takes a prompt and returns a prepared reply. You need no key and no network.

Fill in the functions in `answers.py`. `NOT_FOUND`, `ORDERS`, `one_line` and `read_json` are given. A chunk is a dictionary with at least `page` and `text`.

1. `show_sources(chunks)`: return one text with all chunks. Put `[1] `, `[2] ` and so on in front of each, and one empty line between them. Replace every `<` in a text by `(` and every `>` by `)`.
2. `build_prompt(question, chunks)`: return a prompt with the task, the text from question 1 between `<sources>` and `</sources>`, the question and the answer format. Write each of these two tags only once, because the tests count them. The model should answer with JSON that has three keys: `answer`, `source` (the number) and `quote` (words copied from that source). Tell it to use only the sources, and to write `null` if they don't hold the answer.
3. `quote_is_real(quote, text)`: return `True` if the quote has at least 3 words and stands in the text. Capitals, extra spaces and line breaks don't matter.
4. `find_problems(reply, chunks)`: `reply` is the dictionary from the model. Return a list with one sentence for each problem, or an empty list:
   - `answer` must be text that isn't empty.
   - `source` must be a whole number from 1 to the number of chunks.
   - `quote` must be text that is real in the chunk that `source` names. Compare it with the text as `show_sources` shows it, because that is what the model saw. Check this only if the source exists.
5. `answer_question(question, chunks, ask)`: call the model, read the JSON and check it. Return a dictionary with `answer`, `page` (the page of the source) and `quote`. If there are no chunks, don't call the model. In that case, and for a reply that you can't read or that has a problem, return `NOT_FOUND` as the answer and `None` for the other two.
6. `pages_with_orders(chunks)`: a document can hold sentences that are meant for the model. Return a list of the pages where a chunk contains a phrase from `ORDERS`. Name each page once, in the order of the chunks. Capitals and line breaks don't matter.
7. `refusal_report(questions, assistant)`: the manager asks how often the assistant answers, and how often it admits that it doesn't know. `assistant(question)` returns a dictionary as in question 5, and it has refused if `page` is `None`. `questions` is `data/handbook/questions.csv`. Return `answered`, the share of questions with a page that got an answer, and `refused`, the share of questions without a page that were refused. Round both to 2 decimals. Ask each question once.

## Test it

```bash
pytest llm/09_sources
```

Only the first test runs at the start. When it passes, open `test_answers.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- In an f-string, write `{{` and `}}` to get a single curly bracket.
- Question 4: in Python, `True` also counts as the number 1. `type(source) is int` is stricter than `isinstance`.
- Question 4: `reply.get("source")` gives `None` when the key is missing, and doesn't crash.
- `read_json` raises a `ValueError` when it can't read the reply.
