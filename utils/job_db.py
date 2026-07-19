import sqlite3

DB = "data/jobs.db"

def save_jobs(jobs):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    inserted = 0

    for job in jobs:
        cursor.execute("""
        INSERT OR IGNORE INTO jobs
        (company,title,location,job_url,source)
        VALUES (?,?,?,?,?)
        """, (
            job["company"],
            job["title"],
            job["location"],
            job["url"],
            "Greenhouse"
        ))

        if cursor.rowcount > 0:
            inserted += 1

    conn.commit()
    conn.close()

    return inserted