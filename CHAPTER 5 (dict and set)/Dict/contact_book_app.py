# ==============================================================================
# Mini-Project: Smart Contact Book Application
# Topic: Building a CRUD App (Create, Read, Update, Delete) with Dictionaries
# ==============================================================================
# Run normally to see an automated demonstration:
#     python contact_book_app.py
# Or pass --interactive to use the live menu:
#     python contact_book_app.py --interactive

import sys


def add_contact(book, name, phone, email="", group="General"):
    """Add a new contact to the dictionary using a normalized lowercase key."""
    # Storing keys in lowercase prevents duplicates like "Ram" vs "ram"
    key = name.strip().lower()
    if key in book:
        print(f"[Notice] '{name}' already exists. Use update_contact() to modify.")
        return False

    book[key] = {
        "display_name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip() or "N/A",
        "group": group.strip().title(),
    }
    print(f"[Added] {name} ({phone})")
    return True


def search_contacts(book, query):
    """Find all contacts whose name, phone, or group contains the search query."""
    q = query.strip().lower()
    matches = {}

    for key, info in book.items():
        if (
            q in key
            or q in info["phone"].lower()
            or q in info["group"].lower()
        ):
            matches[key] = info

    return matches


def update_contact(book, name, phone=None, email=None, group=None):
    """Update only the fields provided for an existing contact."""
    key = name.strip().lower()
    if key not in book:
        print(f"[Error] Contact '{name}' not found.")
        return False

    # Update only non-None fields so untouched fields keep their current values
    if phone is not None:
        book[key]["phone"] = phone.strip()
    if email is not None:
        book[key]["email"] = email.strip()
    if group is not None:
        book[key]["group"] = group.strip().title()

    print(f"[Updated] {book[key]['display_name']}")
    return True


def delete_contact(book, name):
    """Remove a contact from the dictionary using .pop()."""
    key = name.strip().lower()
    removed = book.pop(key, None)

    if removed is None:
        print(f"[Error] Contact '{name}' not found.")
        return False

    print(f"[Deleted] {removed['display_name']} ({removed['phone']})")
    return True


def group_contacts_by_category(book):
    """Organize contacts into a new dictionary grouped by their category/group."""
    grouped = {}
    for info in book.values():
        group_name = info["group"]
        grouped.setdefault(group_name, []).append(info["display_name"])
    return grouped


def print_contacts(book, title="All Contacts"):
    """Display contacts sorted alphabetically by display name."""
    print(f"\n=== {title} ({len(book)}) ===")
    if not book:
        print("  (No contacts found)")
        return

    for info in sorted(book.values(), key=lambda c: c["display_name"].lower()):
        print(
            f"  {info['display_name']:<16} | {info['phone']:<14} | "
            f"{info['email']:<22} | [{info['group']}]"
        )


def run_interactive_menu(book):
    """Interactive CLI menu so you can manage contacts live from the terminal."""
    while True:
        print("\n--- Contact Book Menu ---")
        print("1. View all contacts")
        print("2. Add contact")
        print("3. Search contacts")
        print("4. Update phone")
        print("5. Delete contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            print_contacts(book)
        elif choice == "2":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email (optional): ")
            group = input("Group (Family/College/Work): ") or "General"
            add_contact(book, name, phone, email, group)
        elif choice == "3":
            query = input("Search name, phone, or group: ")
            print_contacts(search_contacts(book, query), title=f"Search: '{query}'")
        elif choice == "4":
            name = input("Contact name to update: ")
            phone = input("New phone number: ")
            update_contact(book, name, phone=phone)
        elif choice == "5":
            name = input("Contact name to delete: ")
            delete_contact(book, name)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


def run_demo():
    """Demonstrate all Contact Book features automatically."""
    contacts = {}

    # Create sample contacts
    add_contact(contacts, "Sita Sharma", "9841-112233", "sita@college.edu", "College")
    add_contact(contacts, "Ram Thapa", "9851-445566", "ram@work.com", "Work")
    add_contact(contacts, "Gita Gurung", "9801-778899", "gita@home.org", "Family")
    add_contact(contacts, "Rohan KC", "9841-990011", "rohan@college.edu", "College")

    print_contacts(contacts)

    # Search by partial prefix or group
    college_matches = search_contacts(contacts, "college")
    print_contacts(college_matches, title="College Contacts")

    # Update an existing contact's phone and email
    update_contact(contacts, "Ram Thapa", phone="9851-000111", email="ram.t@work.com")

    # Delete a contact
    delete_contact(contacts, "Gita Gurung")

    # Display grouped summary
    print("\n=== Contacts by Group ===")
    for group_name, names in group_contacts_by_category(contacts).items():
        print(f"  {group_name}: {', '.join(names)}")


if __name__ == "__main__":
    if "--interactive" in sys.argv:
        run_interactive_menu({})
    else:
        run_demo()
