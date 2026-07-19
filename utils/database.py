import sqlite3
from pathlib import Path

# Create data folder if it doesn't exist
Path("data").mkdir(exist_ok=True)

DB_PATH = "data/jobs.db"


def create_database():
    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        title TEXT,
        location TEXT,
        job_url TEXT UNIQUE,
        source TEXT,
        status TEXT DEFAULT 'New',
        applied INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_database()
    print("✅ Database Created Successfully")