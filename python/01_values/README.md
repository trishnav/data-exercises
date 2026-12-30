# 01 Values, strings and conditions

The branch staff at Luit Finance typed names, amounts and phone numbers by hand. You will write six small functions that clean them up.

Open `values.py`. Each task is a function with an empty body. Delete `pass`, write your code there, and send the answer back with `return`.

1. `clean_name(text)`: remove the spaces at both ends and make every word start with a capital. `"  pallabi DEBBARMA "` becomes `"Pallabi Debbarma"`.
2. `to_rupees(text)`: turn an amount written as text into a float. The text may have a `₹` sign, commas and spaces around it. `"₹1,132.00"` becomes `1132.0`.
3. `show_rupees(amount)`: the opposite. Turn a number into text with `₹`, a comma for thousands and two decimals. `1132` becomes `"₹1,132.00"`.
4. `clean_phone(text)`: keep only the last 10 digits. The text may contain spaces, hyphens and `+91`. `"+91 98640-12345"` becomes `"9864012345"`. If the result is not exactly 10 digits, return `None`.
5. `score_band(score)`: return `"good"` for 750 and above, `"fair"` for 650 to 749, `"weak"` below 650, and `"no score"` when the score is `None`.
6. `reminder(name, amount, days_late)`: write the message for the customer. Use your own `clean_name` and `show_rupees` inside it.
   - 0 days or less: `"Pallabi Debbarma: nothing is due."`
   - 1 day: `"Pallabi Debbarma: ₹4,910.00 is 1 day late."`
   - more: `"Pallabi Debbarma: ₹4,910.00 is 20 days late."`

## Test it

```bash
pytest python/01_values
```

Only the first test runs at the start. When it passes, open `test_values.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 6 pass and nothing is skipped.

## Hints

- String methods can follow each other: `text.strip().lower()`.
- `text[-10:]` is the last ten characters. If the text is shorter, you get all of it.
- In `score_band`, which case must you check first, before you compare with a number?
