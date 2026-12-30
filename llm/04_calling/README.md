# 04 Calling a model

You write the functions that send a prompt to a language model and bring back the answer: one for the Gemini API and one for a model on your own computer.

The tests never use the network. They pass in a fake `post` function that remembers what you sent. So you can finish all eight questions without a key.

**Before you begin:** open `.gitignore` in the main folder of this repository. If there is no line `.env`, add it, and commit that change first.

The addresses and model names are at the top of `calling.py`. Fill in the functions.

1. `cost(tokens_in, tokens_out, price_in, price_out)`: return the cost of one call. The prices are for one million tokens.
2. `read_env(text)`: `text` is the content of a `.env` file. Return a dictionary of names and values. Skip empty lines and lines that start with `#`. Remove spaces around names and values, and quotes around values. A value may contain `=`.
3. `get_key(settings, name="GEMINI_API_KEY")`: `settings` is a dictionary. Return the value of `name`. If it is missing or empty, raise a `RuntimeError` whose message contains `name`, and no values.
4. `read_text(answer)`: `answer` is the dictionary that Gemini sends. Go through `answer["steps"]`. In every step of the type `model_output`, take each part of `content` that has the type `text`. Return all the texts joined together. If there is none, raise a `ValueError`.
5. `ask(prompt, key, post=requests.post)`: call `post` with `GEMINI_URL`, `headers`, `json` and a `timeout` of 60 seconds. The key goes in the header `x-goog-api-key`. The body has `model`, `input` and `store` set to `False`. Then call `raise_for_status()` on the response and return its text.
6. `ask_local(prompt, post=requests.post)`: the same for Ollama, with a `timeout` of 300 seconds. The body has `model`, `prompt` and `stream` set to `False`. The answer is under the key `response`.
7. `worth_retrying(error)`: return `True` for a timeout, a connection error, and an HTTP error with the code 408, 429, or 500 and above. Return `False` for everything else.
8. `with_retries(call, tries=3, sleep=time.sleep)`: Luit wants to sort 200 complaints at night, and one busy moment must not stop the work. Run `call()` and return its result. If it raises an error that is worth retrying, wait 1 second and try again, then 2 seconds, then 4. After the last try, or for any other error, let the error through.

## Test it

```bash
pytest llm/04_calling
```

Only the first test runs at the start. When it passes, open `test_calling.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

Then make your real call from the main folder of the repository:

```bash
python llm/04_calling/calling.py "What is an EMI? Answer in one sentence."
python llm/04_calling/calling.py --local "What is an EMI? Answer in one sentence."
```

## Hints

- `line.split("=", 1)` splits only once.
- `answer.get("steps", [])` gives an empty list if there are no steps, so your loop simply does nothing.
- Question 7: the errors are `requests.Timeout`, `requests.ConnectionError` and `requests.HTTPError`. An HTTP error has the number in `error.response.status_code`.
- Question 8: a plain `raise` inside `except` lets the same error go on. `2**attempt` is 1, 2, 4 when `attempt` is 0, 1, 2. Call the `sleep` you were given, so that the test doesn't have to wait.
