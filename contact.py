contacts = {}

while True:
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Save & Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")

        contacts[name] = phone
        print("Contact Added Successfully!")

    elif choice == "2":
        if len(contacts) == 0:
            print("\nNo contacts available.")
        else:
            print("\n-------- Contact List --------")
            print("No.\tName\t\tPhone Number")
            print("--------------------------------------")

            count = 1
            for name, phone in contacts.items():
                print(f"{count}\t{name}\t\t{phone}")
                count += 1

    elif choice == "3":
        name = input("Enter Name to Search: ")

        if name in contacts:
            print("Phone Number:", contacts[name])
        else:
            print("Contact Not Found.")

    elif choice == "4":
        name = input("Enter Name to Delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact Not Found.")

    elif choice == "5":
        file = open("contacts.txt", "w")

        for name, phone in contacts.items():
            file.write(name + "," + phone + "\n")

        file.close()

        print("Contacts Saved Successfully!")
        break

    else:
        print("Invalid Choice.")