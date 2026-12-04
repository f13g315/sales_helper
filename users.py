import csv
from tkinter import Tk, filedialog

def add_contact(conn):
    nickname = input("\nNickname: ")
    full_name = input("Full Name: ")
    info = input("PayPal Info: ")

    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO contacts (nickname, full_name, info) VALUES (?, ?, ?)",
            (nickname.upper(), full_name, info)
        )
        conn.commit()
        print("\nContact added.")
    except Exception as e:
        print(f"Error: {e}")


def lookup_contact(conn):
    nickname = input("\nNickname: ").strip().upper()
    cursor = conn.cursor()

    if nickname == "ALL" or "*":
        cursor.execute(
        "SELECT nickname, full_name, info FROM contacts ORDER BY nickname"
    )

    results = cursor.fetchall()

    for nickname, full_name, info in results:
        print(f"\nNickname: {nickname.title()}")
        print(f"Name: {full_name}")
        print(f"Info: {info}")

    else:
        cursor.execute(
        "SELECT nickname, full_name, info FROM contacts WHERE nickname = ?",
        (nickname,)
    )

    result = cursor.fetchone()

    if result:
        nickname, full_name, info = result

        print(f"\nNickname: {nickname.title()}")
        print(f"Name: {full_name}")
        print(f"Info: {info}")
    else:
        print("\nUser not found.")


def import_contacts(conn):
    root = Tk()
    root.withdraw()

    filename = filedialog.askopenfilename(
        title="Select Contacts CSV",
        filetypes=[("CSV Files", "*.csv")]
    )
    root.destroy()

    if not filename:
        print("\nNo file selected.")
        return
    
    try:
        with open(filename, newline='', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)

            cursor = conn.cursor()
            imported = 0

            for row in reader:
                cursor.execute(
                    """
                    INSERT INTO contacts
                    (nickname, full_name, info)
                    VALUES (?, ?, ?)
                    ON CONFLICT(nickname)
                    DO UPDATE SET
                        full_name = excluded.full_name,
                        info = excluded.info
                    """,
                    (
                        row["nickname"].upper(),
                        row["full_name"],
                        row["info"]
                    )
                )

                imported += 1
            conn.commit()
            print(f"\nImported {imported} contacts.")

    except Exception as e:
        print(f"\nImport failed: {e}")
