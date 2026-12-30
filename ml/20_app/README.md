# 20 A page for the branch

The branch staff at Luit Finance want to type in four facts and see if the next EMI will bounce. You write the logic in `logic.py` and the page in `app.py`.

First the functions in `logic.py`. `load_emis()` and `train_model()` are done for you.

1. `make_row(past_bounces, bounced_last, income, emi)`: return a DataFrame with one row and the columns of `FEATURES`, in that order. `bounced_last` comes in as True or False and must be 1 or 0 in the table. `emi_to_income` is the EMI divided by the income.
2. `find_problem(past_bounces, bounced_last, income, emi)`: check in this order and return the first sentence that fits. If all is well, return an empty string.
   - `"The income must be more than 0."`
   - `"The EMI must be more than 0."`
   - `"The last payment bounced, so there is at least 1 past bounce."` if `bounced_last` is True and `past_bounces` is 0
3. `risk_percent(model, row)`: return the risk in percent, rounded to a whole number (an `int`).
4. `advice(percent)`: from 30, return `"Call the customer before the due date"`. From 15, return `"Send a reminder"`. Below that, return `"Do nothing"`.

Then the page in `app.py`:

5. Write a function `get_model()` without parameters. It loads the EMIs and returns the trained model. Make sure that Streamlit runs it only once.
6. Add the title `Will the next EMI bounce?` and four inputs. The labels are up to you, but use these keys: number inputs with the keys `income`, `emi` and `past_bounces`, and a checkbox with the key `bounced_last`. Start with an income of 25,000, an EMI of 5,000 and 0 past bounces. Let each number go down to 0.
7. Add a button with the key `go`. After a click, show the risk with `st.metric`, such as `8%`, and the advice with `st.write`. Before the click, show no risk.
8. If `find_problem` returns a sentence, show it with `st.error` and don't show a risk.

Look at your page with this command, from the main folder of the repository:

```bash
streamlit run ml/20_app/app.py
```

## Test it

```bash
pytest ml/20_app
```

Only the first test runs at the start. When it passes, open `test_app.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 8 pass and nothing is skipped.

## Hints

- `int(True)` is 1.
- `predict_proba(row)[0, 1]` is a share such as 0.08. Turn it into percent before you round.
- `import logic` is already at the top of `app.py`. Call your functions as `logic.advice(...)`.
- If you stop the page with an error, the test shows you the message. The page in the browser shows it too.
