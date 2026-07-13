import sqlite3

conn = sqlite3.connect("database/medical.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patient_history(
id INTEGER PRIMARY KEY AUTOINCREMENT,
symptoms TEXT,
disease TEXT,
department TEXT,
triage TEXT,
timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database Created")