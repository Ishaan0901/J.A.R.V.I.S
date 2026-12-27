import sqlite3
from config import DB_PATH

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            due_time TEXT,
            status TEXT NOT NULL DEFAULT 'pending',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_message(session_id, role, content):
    conn = get_connection()
    conn.execute(
        "INSERT INTO conversations (session_id, role, content, timestamp) VALUES (?, ?, ?, datetime('now', 'localtime'))",
        (session_id, role, content),
    )
    conn.commit()
    conn.close()

def get_history(session_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT role, content FROM conversations WHERE session_id = ? ORDER BY id",
        (session_id,),
    ).fetchall()
    conn.close()
    return rows

def add_note(title, content):
    conn = get_connection()
    conn.execute("INSERT INTO notes (title, content, created_at) VALUES (?, ?, datetime('now', 'localtime'))", (title, content))
    conn.commit()
    conn.close()


def get_notes():
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, title, content, created_at FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return rows


def add_task(description, due_time=None):
    conn = get_connection()
    conn.execute(
        "INSERT INTO tasks (description, due_time, created_at) VALUES (?, ?, datetime('now', 'localtime'))",
        (description, due_time),
    )
    conn.commit()
    conn.close()


def get_tasks(status="pending"):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, description, due_time, status FROM tasks WHERE status = ? ORDER BY id",
        (status,),
    ).fetchall()
    conn.close()
    return rows


def complete_task(task_id):
    conn = get_connection()
    cur = conn.execute("UPDATE tasks SET status = 'done' WHERE id = ?", (task_id,))
    conn.commit()
    found = cur.rowcount > 0
    conn.close()
    return found



if __name__ == "__main__":
    init_db()
    add_note("Test", "pehla note")
    print(get_notes())
    add_task("Report bhejna", "2026-12-20 18:00")
    print(get_tasks())
    print(complete_task(1))
    print(get_tasks())