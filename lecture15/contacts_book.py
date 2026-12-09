import csv
import os

# ამოცანა 3 - კონტაქტების წიგნი

FILENAME = "contacts.csv"
FIELDS = ["name", "phone", "email"]


def load_contacts():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def save_contacts(contacts):
    with open(FILENAME, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(contacts)


def print_contact(contact):
    print(f"სახელი: {contact['name']} | ტელეფონი: {contact['phone']} | ელ. ფოსტა: {contact['email']}")


def show_all(contacts):
    if not contacts:
        print("კონტაქტები არ არის.")
        return
    for contact in contacts:
        print_contact(contact)


def add_contact(contacts):
    name = input("შეიყვანეთ სახელი: ")
    phone = input("შეიყვანეთ ტელეფონის ნომერი: ")
    email = input("შეიყვანეთ ელ. ფოსტა: ")
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("კონტაქტი დამატებულია.")
    return contacts


def search_contact(contacts):
    name = input("შეიყვანეთ სახელი: ")
    matches = [c for c in contacts if c["name"].lower() == name.lower()]
    if not matches:
        print("კონტაქტი ვერ მოიძებნა.")
        return
    for contact in matches:
        print_contact(contact)


def delete_contact(contacts):
    name = input("შეიყვანეთ სახელი: ")
    remaining = [c for c in contacts if c["name"].lower() != name.lower()]
    if len(remaining) == len(contacts):
        print("კონტაქტი ვერ მოიძებნა.")
        return contacts
    save_contacts(remaining)
    print("კონტაქტი წაშლილია.")
    return remaining


def main():
    contacts = load_contacts()
    while True:
        print("1. ყველა კონტაქტის ნახვა")
        print("2. კონტაქტის დამატება")
        print("3. კონტაქტის ძებნა სახელით")
        print("4. კონტაქტის წაშლა")
        print("5. გასვლა")
        choice = input("აირჩიეთ მოქმედება: ")

        if choice == "1":
            show_all(contacts)
        elif choice == "2":
            contacts = add_contact(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            contacts = delete_contact(contacts)
        elif choice == "5":
            break
        else:
            print("არარსებული მოქმედება. აირჩიეთ 1-დან 5-მდე.")


main()case