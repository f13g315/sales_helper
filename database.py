from sqlcipher3 import dbapi2 as sqlite

DB_FILE = "contacts.db"

def open_db(password):
    conn = sqlite.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA key='{password}';")

    cursor.execute("SELECT count(*) FROM sqlite_master;")
    cursor.fetchone()

    return conn
