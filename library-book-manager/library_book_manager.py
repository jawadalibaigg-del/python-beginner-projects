"""
Library Book Manager
====================
A small command-line program to manage a library's books:
add books, list them, search by title or author,
borrow a book, return a book, and remove a book.

Books are saved to a JSON file (library.json) so the
collection is still there the next time you run the program.

Run it with:
    python library_book_manager.py
Or try the automatic demo (no typing needed):
    python library_book_manager.py --demo
"""

import json
import os
import sys

DATA_FILE = "library.json"


def load_books():
    """Load the saved books from the JSON file.

    Returns an empty list if the file does not exist yet
    (first run) or if the file is empty/corrupted.
    """
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            books = json.load(file)
        return books
    except (json.JSONDecodeError, OSError):
        print("Warning: could not read library.json, starting fresh.")
        return []


def save_books(books):
    """Save the list of books to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(books, file, indent=2)


def add_book(books, title, author, year):
    """Add one book to the list and return the new book dictionary.

    Every book is a dictionary with four keys:
    title, author, year and available (True/False).
    """
    book = {
        "title": title,
        "author": author,
        "year": year,
        "available": True,
    }
    books.append(book)
    return book


def list_books(books):
    """Print every book with its number and borrow status."""
    if not books:
        print("The library is empty. Add a book first!")
        return
    print("\n--- All Books ---")
    for index, book in enumerate(books, start=1):
        status = "Available" if book["available"] else "Borrowed"
        print(f'{index}. "{book["title"]}" by {book["author"]} '
              f'({book["year"]}) - {status}')


def search_books(books, keyword):
    """Return a list of books whose title or author contains the keyword.

    The search is case-insensitive: "python" matches "Python".
    """
    keyword = keyword.lower()
    matches = []
    for book in books:
        if keyword in book["title"].lower() or keyword in book["author"].lower():
            matches.append(book)
    return matches


def borrow_book(books, number):
    """Mark book `number` as borrowed. Returns True if it worked."""
    if number < 1 or number > len(books):
        print("There is no book with that number.")
        return False
    book = books[number - 1]
    if not book["available"]:
        print(f'Sorry, "{book["title"]}" is already borrowed.')
        return False
    book["available"] = False
    print(f'You borrowed "{book["title"]}". Happy reading!')
    return True


def return_book(books, number):
    """Mark book `number` as returned. Returns True if it worked."""
    if number < 1 or number > len(books):
        print("There is no book with that number.")
        return False
    book = books[number - 1]
    if book["available"]:
        print(f'"{book["title"]}" was not borrowed, nothing to return.')
        return False
    book["available"] = True
    print(f'Thank you for returning "{book["title"]}".')
    return True


def remove_book(books, number):
    """Remove book `number` from the list. Returns True if it worked."""
    if number < 1 or number > len(books):
        print("There is no book with that number.")
        return False
    removed = books.pop(number - 1)
    print(f'Removed "{removed["title"]}" from the library.')
    return True


def show_menu():
    """Print the main menu."""
    print("\n===== Library Book Manager =====")
    print("1. Add a book")
    print("2. List all books")
    print("3. Search for a book")
    print("4. Borrow a book")
    print("5. Return a book")
    print("6. Remove a book")
    print("7. Exit")


def run_demo():
    """Run a scripted demo so the program can be tried without typing."""
    books = []
    print("=== Demo: adding 3 books ===")
    add_book(books, "Python Crash Course", "Eric Matthes", 2019)
    add_book(books, "Clean Code", "Robert C. Martin", 2008)
    add_book(books, "Atomic Habits", "James Clear", 2018)
    list_books(books)

    print("\n=== Demo: searching for 'python' ===")
    for book in search_books(books, "python"):
        print(f'Found: "{book["title"]}" by {book["author"]}')

    print("\n=== Demo: borrowing book 1, then trying again ===")
    borrow_book(books, 1)
    borrow_book(books, 1)
    list_books(books)

    print("\n=== Demo: returning book 1 ===")
    return_book(books, 1)
    list_books(books)

    print("\n=== Demo: removing book 3 ===")
    remove_book(books, 3)
    list_books(books)
    print("\nDemo finished. Total books left:", len(books))


def main():
    """Run the interactive menu loop."""
    books = load_books()
    print(f"Welcome! Your library has {len(books)} book(s) saved.")

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            title = input("Book title: ").strip()
            author = input("Author: ").strip()
            year = input("Publication year: ").strip()
            if not title or not author or not year.isdigit():
                print("Please enter a title, an author and a number year.")
                continue
            add_book(books, title, author, int(year))
            save_books(books)
            print(f'Added "{title}".')

        elif choice == "2":
            list_books(books)

        elif choice == "3":
            keyword = input("Search by title or author: ").strip()
            matches = search_books(books, keyword)
            if matches:
                print(f"\nFound {len(matches)} book(s):")
                for book in matches:
                    status = "Available" if book["available"] else "Borrowed"
                    print(f'- "{book["title"]}" by {book["author"]} - {status}')
            else:
                print("No book matched your search.")

        elif choice == "4":
            list_books(books)
            number = input("Book number to borrow: ").strip()
            if number.isdigit() and borrow_book(books, int(number)):
                save_books(books)

        elif choice == "5":
            list_books(books)
            number = input("Book number to return: ").strip()
            if number.isdigit() and return_book(books, int(number)):
                save_books(books)

        elif choice == "6":
            list_books(books)
            number = input("Book number to remove: ").strip()
            if number.isdigit() and remove_book(books, int(number)):
                save_books(books)

        elif choice == "7":
            save_books(books)
            print("Library saved. Goodbye!")
            break

        else:
            print("Invalid choice, please enter a number from 1 to 7.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        run_demo()
    else:
        main()
