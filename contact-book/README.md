# Contact Book

A simple command-line contact book written in Python. Add, view, search, update and delete contacts — and your contacts are saved to a JSON file so they are still there the next time you open the program.

## Features

- Add a contact with a name, phone number and optional email
- View all contacts, sorted alphabetically
- Search contacts by name, phone or email
- Update a contact's phone number or email
- Delete a contact
- Contacts are saved automatically to `contacts.json`

## How to run

```bash
python contact_book.py
```

Then choose an option from the menu:

```
=== Contact Book ===
1. Add contact
2. View all contacts
3. Search contacts
4. Update contact
5. Delete contact
6. Exit
```

## Example

```
Welcome! You have 0 contact(s) saved.

=== Contact Book ===
1. Add contact
...
Choose an option (1-6): 1
Name: Ayesha Khan
Phone: 0300-1234567
Email: ayesha@example.com
Added Ayesha Khan.
```

## What I learned

- Reading and writing JSON files with the `json` module
- Storing data in a file so it persists between runs
- Working with lists of dictionaries
- Searching and filtering with list comprehensions
- Building a menu-driven program with a `while` loop
- Splitting a program into small reusable functions
