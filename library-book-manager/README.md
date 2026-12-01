# Library Book Manager

A command-line program to manage a small library: add books, list them, search by title or author, borrow a book, return a book, and remove a book. Books are saved to a `library.json` file so your collection is still there the next time you run the program.

## Features

- Add books with title, author and publication year
- List all books with their borrow status (Available / Borrowed)
- Case-insensitive search by title or author
- Borrow and return books — a borrowed book cannot be borrowed again until it is returned
- Remove books from the library
- Automatic saving to `library.json` (JSON file storage)
- `--demo` mode runs a scripted tour of every feature without typing

## How to Run

```bash
# Interactive menu
python library_book_manager.py

# Automatic demo (no typing needed)
python library_book_manager.py --demo
```

No extra packages are needed — it uses only the Python standard library.

## Example

```
===== Library Book Manager =====
1. Add a book
2. List all books
3. Search for a book
4. Borrow a book
5. Return a book
6. Remove a book
7. Exit

--- All Books ---
1. "Python Crash Course" by Eric Matthes (2019) - Available
2. "Clean Code" by Robert C. Martin (2008) - Borrowed
```

## What Was Learned

- **Dictionaries** — each book is a dictionary with `title`, `author`, `year` and `available` keys
- **Lists** — the whole library is a list of book dictionaries
- **Functions** — one function per job: `add_book`, `search_books`, `borrow_book`, and so on
- **JSON file handling** — `json.dump` saves the books and `json.load` reads them back
- **`enumerate()`** — numbering the books starting from 1 when listing them
- **Input validation** — checking book numbers are in range and years are digits before using them
- **The `while True` menu loop** — keeps showing the menu until the user picks Exit
- **`if __name__ == "__main__"`** — runs the program only when the file is executed directly
