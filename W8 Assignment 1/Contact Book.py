# Amarnath Pohanerkar
# Date - 10-24-2026
# Python program that collects contacts, stores them in a list of dictionaries.

# Importing json module.
import json

# Defined the list named contacts.
contacts = []

# Ask how many contacts the user wants to enter.
while True:
    try:
        number_of_contacts = int(input("How many contacts would you like to enter? "))

        if number_of_contacts > 0:
            break

        print("Please enter a number greater than zero.")

    except ValueError:
        print("Please enter a valid whole number.")

# Collect each contact and store it in the list.
for contact_number in range(1, number_of_contacts + 1):
    print(f"\nEnter information for contact #{contact_number}:")

    name = input("Name: ").strip()
    phone = input("Phone number: ").strip()
    email = input("Email address: ").strip()

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)

# Save the list of dictionaries to a JSON file.
with open("contacts.json", "w", encoding="utf-8") as file:
    json.dump(contacts, file, indent=4)

print("\nContacts saved successfully to contacts.json.")

# Read and print the actual saved file for the required screenshot.
print("\nContents of contacts.json:")

with open("contacts.json", "r", encoding="utf-8") as file:
    print(file.read())