# Task 5: Contact Book
# Python Programming Internship - CODSOFT

contacts = []

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("Contact added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        print("\nContact List:")
        for i, contact in enumerate(contacts):
            print(f"{i+1}. {contact['name']} - {contact['phone']}")

def search_contact():
    search = input("Enter name or phone to search: ")
    found = False

    for contact in contacts:
        if search.lower() in contact["name"].lower() or search in contact["phone"]:
            print("\nContact Found:")
            print("Name:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            print("Address:", contact["address"])
            found = True

    if not found:
        print("Contact not found.")

def update_contact():
    view_contacts()
    index = int(input("Enter contact number to update: ")) - 1

    if 0 <= index < len(contacts):
        contacts[index]["name"] = input("Enter new name: ")
        contacts[index]["phone"] = input("Enter new phone: ")
        contacts[index]["email"] = input("Enter new email: ")
        contacts[index]["address"] = input("Enter new address: ")
        print("Contact updated successfully!")
    else:
        print("Invalid contact number.")

def delete_contact():
    view_contacts()
    index = int(input("Enter contact number to delete: ")) - 1

    if 0 <= index < len(contacts):
        contacts.pop(index)
        print("Contact deleted successfully!")
    else:
        print("Invalid contact number.")

while True:
    print("\n--- CONTACT BOOK ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Exiting Contact Book. Goodbye 👋")
        break

    else:
        print("Invalid choice. Try again.")
