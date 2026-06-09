import sqlite3
import os
import hashlib

DB_DIR = os.path.join(os.path.dirname(__file__))
DB_PATH = os.path.join(DB_DIR, 'restaurant.db')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS TAIKHOAN (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    full_name TEXT
);

CREATE TABLE IF NOT EXISTS MENU (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS INVOICE (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total REAL NOT NULL,
    created_at TEXT NOT NULL
);
'''

SAMPLE_USERS = [
    ("admin", "admin123", "Administrator"),
    ("user", "user123", "Staff User")
]

SAMPLE_MENU = [
    ("Phở bò", 45000),
    ("Cơm gà", 60000),
    ("Bún chả", 55000)
]

SAMPLE_INVOICES = [
    (123450.0, '2026-06-08 10:12:00'),
    (54321.0, '2026-06-08 12:30:00'),
    (76500.0, '2026-06-09 09:05:00')
]


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def ensure_db():
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.executescript(SCHEMA)

    # insert sample menu only when empty to avoid duplicates
    cur.execute('SELECT COUNT(*) FROM MENU')
    if cur.fetchone()[0] == 0:
        for name, price in SAMPLE_MENU:
            cur.execute("INSERT INTO MENU (name, price) VALUES (?, ?)", (name, price))

    # insert sample invoices only when empty to avoid duplicates
    cur.execute('SELECT COUNT(*) FROM INVOICE')
    if cur.fetchone()[0] == 0:
        for total, created in SAMPLE_INVOICES:
            cur.execute('INSERT INTO INVOICE (total, created_at) VALUES (?, ?)', (total, created))

    # insert sample users with hashed passwords if no accounts exist
    cur.execute('SELECT COUNT(*) FROM TAIKHOAN')
    if cur.fetchone()[0] == 0:
        for u, p, n in SAMPLE_USERS:
            cur.execute("INSERT INTO TAIKHOAN (username, password, full_name) VALUES (?, ?, ?)", (u, hash_password(p), n))

    conn.commit()
    conn.close()


if __name__ == '__main__':
    ensure_db()
