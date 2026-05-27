import sqlite3
from fastapi import FastAPI

app = FastAPI()

@app.get("/alerts")
def get_alerts():
    conn = sqlite3.connect("alerts.db")
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT * FROM alerts ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]
