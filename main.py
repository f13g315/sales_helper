import os
import time
from init import create_database
from database import open_db
from getpass import getpass
from users import add_contact, lookup_contact, import_contacts

DB_FILE = "contacts.db"
MAX_ATTEMPTS = 3
attempts = 0

if not os.path.exists(DB_FILE):
    print("Database not found.")
    password = getpass("Create a password: ")
    create_database(password)
    print("Database initialized.")

while attempts < MAX_ATTEMPTS:
    password = getpass("Enter your password: ")
    try:
        conn = open_db(password)
        break
    except Exception:
        attempts += 1
        if attempts < MAX_ATTEMPTS:
            print("Incorrect password.")
        else:
            print("Too many failed attempts.")
            quit()

while True:
    print("\nChoose an operation\n1: Add User\n2: Lookup\n3: Import CSV\nQ: Quit\n")
    choice = input("").upper()
    if choice == "1":
        add_contact(conn)
    elif choice == "2":
        lookup_contact(conn)
    elif choice == "3":
        import_contacts(conn)
    elif choice == "Q":
        break
    else:
        print("Invalid choice.")

conn.close()
