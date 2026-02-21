import sqlite3
from datetime import datetime

db_name = "jobs.db"

def init_db():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY,
            topic TEXT,
            status TEXT,
            result TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("Database created")

def create_job(job_id:str, topic: str):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO jobs (id, topic, status, created_at) VALUES (?, ?, ?, ?)",
        (job_id, topic, "PENDING", datetime.now().isoformat())
    )
    conn.commit()
    conn.close()


def update_job_status(job_id: str, status: str, result: str = None):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    if status == "COMPLETED" or status == "FAILED":
        completion_time = datetime.now().isoformat()
        cursor.execute(
            "UPDATE jobs SET status = ?, result = ?, created_at = ? WHERE id = ?", 
            (status, result, completion_time, job_id)
        )
    else:
        cursor.execute("UPDATE jobs SET status = ? WHERE id = ?", (status, job_id))
        
    conn.commit()
    conn.close()

def get_job(job_id:str):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM jobs WHERE id = ?", (job_id,))
    job = cursor.fetchone()
    conn.close()

    if job:
        return {"id": job[0], "topic": job[1], "status": job[2], "result": job[3], "created_at": job[4]}
    return None

init_db()