# Text Analyzer

A beginner Python program that analyzes any text and reports useful facts
about it: word count, character count, sentence and paragraph counts,
average word length, the longest word, the 5 most common words, and an
estimated reading time.

## Features

- Analyze text you type or paste
- Analyze a text file from your computer
- Built-in sample text so you can try it instantly
- Word, character, sentence and paragraph counts
- Most common words (using `collections.Counter`)
- Estimated reading time (about 200 words per minute)
- Handles errors politely when a file is missing

## How to run

```bash
python text_analyzer.py
```

Then choose an option from the menu:

1. Type or paste text — finish by pressing Enter on an empty line
2. Analyze a text file — enter the file name, for example `sample.txt`
3. Analyze the built-in sample text
4. Quit

No extra libraries are needed — only Python's standard library.

## What was learned

- **Strings and string methods** — `split()`, `strip()`, `lower()`, `replace()`
- **Lists and list comprehensions** — building the clean word list
- **Dictionaries** — returning all results together from `analyze_text()`
- **Sets** — `set(words)` to count unique words
- **`collections.Counter`** — counting word frequency and `most_common()`
- **Regular expressions (`re`)** — counting sentence-ending marks
- **Functions** — one small job per function
- **File reading with `with open(...)`** — safe file handling
- **`try/except`** — friendly errors when a file does not exist
