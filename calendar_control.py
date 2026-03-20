import sqlite3
from datetime import datetime

DB_NAME = "ellis_memory.db"

def add_reminder(event, time, date=None):
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
    
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO reminders (event, time, date) VALUES (?, ?, ?)", (event, time, date))
    conn.commit()
    conn.close()
    return f"Reminder set: '{event}' at {time} on {date}."

def get_reminders():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT event, time, date FROM reminders ORDER BY date, time")
    reminders = c.fetchall()
    conn.close()
    
    if not reminders:
        return "You have no upcoming reminders."
    
    response = "Upcoming Reminders:\n"
    for r in reminders:
        response += f"• {r[0]} - {r[1]} ({r[2]})\n"
    return response

def clear_reminders():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM reminders")
    conn.commit()
    conn.close()
    return "All reminders cleared."
