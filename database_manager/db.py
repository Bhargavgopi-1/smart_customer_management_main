import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect("database/customer.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    gender TEXT,
    salary REAL,
    city TEXT,
    email TEXT,
    segment TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")