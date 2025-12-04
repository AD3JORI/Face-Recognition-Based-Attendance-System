import sqlite3
from datetime import datetime

DB_PATH = "attendance.db"

def ensure_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def mark_attendance(name, ts=None):
    ensure_db()
    if ts is None:
        from datetime import datetime, timezone, timedelta
        # fallback: use Nigerian time if none passed
        ts = datetime.now(timezone(timedelta(hours=1))).isoformat(timespec='seconds')
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO attendance (name, timestamp) VALUES (?, ?)", (name, ts))
    conn.commit()
    conn.close()
    print(f"[ATTENDANCE] {name} at {ts}")



def load_labels():
    return None