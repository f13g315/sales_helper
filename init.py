from sqlcipher3 import dbapi2 as sqlite

def create_database(password):
    conn = sqlite.connect("contacts.db")
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA key='{password}';")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nickname TEXT NOT NULL UNIQUE,
        full_name TEXT,
        info TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    conn.close()
