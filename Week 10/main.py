
from database import (
    init_db,
    add_record,
    get_all_records,
    get_record,
    update_record,
    delete_record
)


# Get input and reject empty values
def get_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


# Get and validate a contact ID
def get_id():
    while True:
        value = input("Enter contact ID: ").strip()

        if value.isdigit() and int(value) > 0:
            return int(value)

        print("Please enter a valid ID.")


# Display one contact
def display_contact(contact):
    print("\nContact Details")
    print("ID:", contact[0])
    print("First Name:", contact[1])
    print("Last Name:", contact[2])
    print("Email:", contact[3])
    print("Phone:", contact[4])


# Add a contact
def add_contact():
    print("\nAdd New Contact")

    first_name = get_input("First name: ")
    last_name = get_input("Last name: ")
    email = get_input("Email: ")
    phone = get_input("Phone: ")

    try:
        contact_id = add_record(first_name, last_name, email, phone)
        print("Contact added successfully. ID:", contact_id)

    except ValueError as error:
        print(error)

    except Exception as error:
        print("An error occurred:", error)


# View all contacts
def view_contacts():
    try:
        records = get_all_records()

        if not records:
            print("No contacts found.")
            return

        print("\nAll Contacts")

        for contact in records:
            display_contact(contact)

    except Exception as error:
        print("An error occurred:", error)


# Find a contact
def find_contact():
    contact_id = get_id()

    try:
        contact = get_record(contact_id)

        if contact is None:
            print("Contact not found.")
        else:
            display_contact(contact)

    except Exception as error:
        print("An error occurred:", error)


# Update a contact
def edit_contact():
    contact_id = get_id()

    try:
        contact = get_record(contact_id)

        if contact is None:
            print("Contact not found.")
            return

        print("Enter the new contact details.")

        first_name = get_input("First name: ")
        last_name = get_input("Last name: ")
        email = get_input("Email: ")
        phone = get_input("Phone: ")

        updated = update_record(
            contact_id,
            first_name,
            last_name,
            email,
            phone
        )

        if updated:
            print("Contact updated successfully.")
        else:
            print("Contact could not be updated.")

    except ValueError as error:
        print(error)

    except Exception as error:
        print("An error occurred:", error)


# Delete a contact
def remove_contact():
    contact_id = get_id()

    try:
        deleted = delete_record(contact_id)

        if deleted:
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    except Exception as error:
        print("An error occurred:", error)


# Main menu
def main():
    init_db()

    while True:
        print("\nCONTACT MANAGEMENT SYSTEM")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Find Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            find_contact()

        elif choice == "4":
            edit_contact()

        elif choice == "5":
            remove_contact()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
