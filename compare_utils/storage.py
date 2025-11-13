import sqlite3
from pathlib import Path

def init_db(db_path="output/results.db"):
    """Initialize SQLite database for comparison results."""
    Path("output").mkdir(exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("""
    CREATE TABLE IF NOT EXISTS results (
        policy_id TEXT,
        similarity REAL,
        diff_lines INTEGER,
        status TEXT
    )
    """)
    conn.commit()
    return conn


def save_results(conn, results):
    """Insert comparison results into the database."""
    if not results:
        print("⚠️  No results to save.")
        return
    with conn:
        conn.executemany("INSERT INTO results VALUES (?, ?, ?, ?)", results)
