phone_book = {}

def add_contact():
    name = input("Enter name: ")
    number = input("Enter phone number: ")
    phone_book[name] = number
    print("Contact added successfully!")

def search_contact():
    name = input("Enter name to search: ")
    if name in phone_book:
        print("Phone Number:", phone_book[name])
    else:
        print("Contact not found!")

def update_contact():
    name = input("Enter name to update: ")
    if name in phone_book:
        number = input("Enter new number: ")
        phone_book[name] = number
        print("Contact updated!")
    else:
        print("Contact not found!")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in phone_book:
        del phone_book[name]
        print("Contact deleted!")
    else:
        print("Contact not found!")

while True:
    print("\n--- PHONE BOOK ---")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")