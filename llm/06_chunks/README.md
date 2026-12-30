# 06 Splitting documents

The staff handbook of Luit Finance has 14 pages in `data/handbook`. An assistant will answer questions from it, but it should read a few short pieces, not the whole book. You write the code that cuts the pages into pieces, called chunks.

Open one page before you begin, for example `data/handbook/06-late-fees.md`. Look at its title, the notice, the page number and the headings.

Fill in the functions in `chunks.py`. `one_line` is given.

1. `count_words(text)`: return the number of words. Spaces and line breaks separate words.
2. `clean_page(text)`: every page has a notice (a line that starts with `>`) and a line that starts with `Page LH-`. Return the text without these lines, and without empty space at the beginning and the end. Change nothing else.
3. `split_by_size(text, size, overlap=0)`: return a list of pieces with `size` words each, joined by single spaces. Each piece begins with the last `overlap` words of the piece before. Stop as soon as a piece reaches the end of the text, so the last piece may be shorter. If `overlap` isn't smaller than `size`, raise a `ValueError`.
4. `split_by_heading(text)`: `text` is a cleaned page. Return a list of tuples `(heading, body)`. A new section begins at each line that starts with `## `. The heading comes without the `## `. The text before the first `## ` gets the heading `""`. The title line, which starts with `# `, belongs to no section. Remove empty space around each body, and leave out sections with an empty body.
5. `make_chunks(page, text)`: `text` is the raw text of a file and `page` its name without `.md`. Clean it, split it by heading, and return a list of dictionaries with these keys:
   - `id`: the page, a `#` and a number that counts from 0, such as `06-late-fees#1`
   - `page` and `heading`
   - `text`: the first line is `Title > Heading`, or only the title if the heading is empty. The body follows on the next line.
6. `load_chunks(folder)`: return the chunks of all `.md` files in the folder as one list, in the order of the file names.
7. `lost_questions(chunks, questions)`: the manager asks if any answer gets lost when you cut. `questions` is the table `data/handbook/questions.csv`. Its column `evidence` holds a few words from the page that carry the answer. Return a list with the `question_id` of each question whose evidence isn't complete in any single chunk of the right `page`. Skip questions without a page. Use `one_line` on both texts before you compare.

## Test it

```bash
pytest llm/06_chunks
```

Only the first test runs at the start. When it passes, open `test_chunks.py`, delete the `@pytest.mark.skip` line above the next test, and run it again. You're done when all 7 pass and nothing is skipped.

## Hints

- `text.split()` cuts at every kind of empty space and never returns empty words.
- `line.startswith((">", "Page LH-"))` checks two beginnings at once. Note the double brackets.
- Question 3: `range(start, stop, step)` can jump forward. How far does the start move when three words of a piece are repeated?
- Question 4: keep a current heading and a current list of lines. When a new heading comes, store the old section first. Don't forget the last section.
- `Path(folder).glob("*.md")` finds the files, and `path.stem` is the name without the ending.
