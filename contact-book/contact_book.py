"""Contact Book — a simple command-line address book.

Save, search, list, update and delete contacts. Contacts are stored as
JSON in contacts.json next to this file, so they survive between runs.

Uses only the Python standard library.
"""

import json
import os

CONTACTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contacts.json")


def load_contacts():
    """Load the contact list from disk (empty list if the file is missing)."""
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_contacts(contacts):
    """Write the contact list to disk."""
    with open(CONTACTS_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


def add_contact(contacts, name, phone, email=""):
    """Add a contact. Returns True if added, False if the name exists."""
    if find_contact(contacts, name) is not None:
        return False
    contacts.append({"name": name, "phone": phone, "email": email})
    return True


def find_contact(contacts, name):
    """Return the contact with this name (case-insensitive) or None."""
    name = name.strip().lower()
    for contact in contacts:
        if contact["name"].lower() == name:
            return contact
    return None


def search_contacts(contacts, query):
    """Return every contact whose name, phone or email contains the query."""
    query = query.strip().lower()
    return [
        c
        for c in contacts
        if query in c["name"].lower()
        or query in c["phone"].lower()
        or query in c["email"].lower()
    ]


def delete_contact(contacts, name):
    """Delete the contact with this name. Returns True if one was deleted."""
    contact = find_contact(contacts, name)
    if contact is None:
        return False
    contacts.remove(contact)
    return True


def update_contact(contacts, name, phone=None, email=None):
    """Update a contact's phone and/or email. Returns True if found."""
    contact = find_contact(contacts, name)
    if contact is None:
        return False
    if phone is not None:
        contact["phone"] = phone
    if email is not None:
        contact["email"] = email
    return True


def show_contact(contact):
    """Print one contact in a readable line."""
    email = f" | {contact['email']}" if contact["email"] else ""
    print(f"- {contact['name']} | {contact['phone']}{email}")


def print_menu():
    print("\n=== Contact Book ===")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search contacts")
    print("4. Update contact")
    print("5. Delete contact")
    print("6. Exit")


def main():
    contacts = load_contacts()
    print(f"Welcome! You have {len(contacts)} contact(s) saved.")

    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email (optional): ").strip()
            if not name or not phone:
                print("Name and phone are required.")
                continue
            if add_contact(contacts, name, phone, email):
                save_contacts(contacts)
                print(f"Added {name}.")
            else:
                print(f"{name} is already in your contacts.")

        elif choice == "2":
            if not contacts:
                print("No contacts yet.")
            else:
                print(f"\nAll contacts ({len(contacts)}):")
                for contact in sorted(contacts, key=lambda c: c["name"].lower()):
                    show_contact(contact)

        elif choice == "3":
            query = input("Search for: ").strip()
            results = search_contacts(contacts, query)
            if not results:
                print("No matching contacts.")
            else:
                print(f"\nFound {len(results)} contact(s):")
                for contact in results:
                    show_contact(contact)

        elif choice == "4":
            name = input("Name of contact to update: ").strip()
            phone = input("New phone (leave blank to keep): ").strip()
            email = input("New email (leave blank to keep): ").strip()
            if update_contact(
                contacts,
                name,
                phone=phone or None,
                email=email or None,
            ):
                save_contacts(contacts)
                print(f"Updated {name}.")
            else:
                print(f"No contact named {name}.")

        elif choice == "5":
            name = input("Name of contact to delete: ").strip()
            if delete_contact(contacts, name):
                save_contacts(contacts)
                print(f"Deleted {name}.")
            else:
                print(f"No contact named {name}.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, please pick 1-6.")


if __name__ == "__main__":
    main()
