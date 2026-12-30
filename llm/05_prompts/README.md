# 05 Writing prompts

Luit wants a language model to sort complaints and write a short summary of each. You build the prompt, check the answer in code, and decide what happens when the answer is wrong.

A prompt is only text and an answer is only text, so all of this can be tested without a model. The tests pass in a fake `ask` function. It takes a prompt and returns a prepared answer.

Fill in the functions in `prompts.py`. The list `TEAMS` is given.

1. `build_prompt(task, context, answer_format)`: return one text with three parts. Each part has a title line (`Task:`, `Context:`, `Answer format:`), then the content on the next line. Put one empty line between the parts, and nothing at the end.
2. `show_examples(examples)`: `examples` is a list of tuples `(message, answer)`, where `answer` is a dictionary. For each one, write the line `Message: ...` and the line `Answer: ...` with the answer as JSON. Put one empty line between examples.
3. `wrap_message(text)`: return three lines: `<message>`, the text, `</message>`. Replace every `<` in the text by `(` and every `>` by `)`, so that a customer can't close the tag.
4. `read_json(answer)`: models like to write around the JSON. Take the part from the first `{` to the last `}` and return it as a dictionary. If there is no such part, or it isn't correct JSON, raise a `ValueError`.
5. `find_problems(data)`: return a list with one sentence for each problem. `team` must be in `TEAMS`. `urgent` must be `True` or `False`. `summary` must be text with 1 to 15 words. A good answer gives an empty list.
6. `sort_complaint(text, ask, tries=2)`: build a prompt that names the teams and holds the wrapped message, call `ask(prompt)`, read the JSON and check it. If it is good, return the dictionary. If not, ask again with the same prompt plus the problems you found. After `tries` bad answers, return a dictionary with the same three keys, in which `team` is `"a person"`.
7. `share_right(examples, ask)`: before Luit uses this, the manager asks how often it is right. `examples` is a list of `(text, right team)`. Return the share (0 to 1) that `sort_complaint` sends to the right team.

## Test it

```bash
pytest llm/05_prompts
```

Only the first test runs at the start. When it passes, open `test_prompts.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `json.dumps(dictionary)` makes text from a dictionary, `json.loads(text)` goes the other way.
- `text.find("{")` gives the first position, `text.rfind("}")` the last one. Both give -1 if there is none.
- `json.JSONDecodeError` is already a kind of `ValueError`.
- `isinstance(value, bool)` is only true for `True` and `False`.
- Question 6: a `ValueError` from question 4 is one more kind of problem. Catch it and treat it like the others.
