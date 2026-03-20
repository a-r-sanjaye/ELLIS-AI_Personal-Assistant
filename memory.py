import sqlite3

DB_NAME = "ellis_memory.db"

def init_memory():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        ai TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        note TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        done BOOLEAN DEFAULT 0
    )
    """)
    
    c.execute("""
    CREATE TABLE IF NOT EXISTS reminders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event TEXT,
        time TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_conversation(user, ai):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute(
        "INSERT INTO conversations (user, ai) VALUES (?, ?)",
        (user, ai)
    )

    conn.commit()
    conn.close()


def save_note(note):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute(
        "INSERT INTO notes (note) VALUES (?)",
        (note,)
    )

    conn.commit()
    conn.close()

# Aliases for ai_brain.py
save_memory = save_note

def get_notes():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("SELECT * FROM notes")
    notes = c.fetchall()

    conn.close()
    return notes

# Aliases for ai_brain.py
def get_memories():
    notes = get_notes()
    return [n[1] for n in notes]

def get_recent_conversations(limit=5):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT user, ai FROM conversations ORDER BY id DESC LIMIT ?", (limit,))
    history = c.fetchall()
    conn.close()
    return history[::-1]

# -----------------------------
# Task Persistence
# -----------------------------

def db_add_task(task):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO tasks (task, done) VALUES (?, ?)", (task, 0))
    conn.commit()
    conn.close()

def db_get_tasks():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT task, done FROM tasks")
    tasks = c.fetchall()
    conn.close()
    return [{"task": t[0], "done": bool(t[1])} for t in tasks]

def db_complete_task(task_name):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE tasks SET done = 1 WHERE task LIKE ?", (f"%{task_name}%",))
    count = c.rowcount
    conn.commit()
    conn.close()
    return count > 0
