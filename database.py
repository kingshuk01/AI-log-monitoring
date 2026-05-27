import sqlite3

conn = sqlite3.connect("alerts.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    log TEXT,
    severity TEXT,
    root_cause TEXT,
    recommendation TEXT
)
""")

conn.commit()
conn.close()
