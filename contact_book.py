import os

# File to store contacts
CONTACTS_FILE = "contacts.txt"

# Function to load contacts from file
def load_contacts():
    contacts = {}
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as f:
            for line in f:
                name, phone, email = line.strip().split(",")
                contacts[name] = {"phone": phone, "email": email}
    return contacts

# Function to save contacts to file
def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as f:
        for name, info in contacts.items():
            f.write(f"{name},{info['phone']},{info['email']}\n")

# Function to add a new contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"✅ Contact '{name}' added successfully!\n")

# Function to view all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.\n")
    else:
        print("\n📒 Contact List:")
        for name, info in contacts.items():
            print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")
        print()

# Function to search contact
def search_contact(contacts):
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"Found: {name} → Phone: {contacts[name]['phone']}, Email: {contacts[name]['email']}\n")
    else:
        print("Contact not found.\n")

# Function to delete a contact
def delete_contact(contacts):
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"🗑️ Contact '{name}' deleted successfully!\n")
    else:
        print("Contact not found.\n")

# Main program loop
def main():
    contacts = load_contacts()
    while True:
        print("===== Contact Book Menu =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
