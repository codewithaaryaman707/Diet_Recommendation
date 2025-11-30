import sqlite3

def init_db():
    conn = sqlite3.connect("diet.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS user_progress(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        weight REAL,
        height REAL,
        goal TEXT,
        calories INTEGER,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()

def insert_progress(age, weight, height, goal, calories):
    conn = sqlite3.connect("diet.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO user_progress(age, weight, height, goal, calories) VALUES(?,?,?,?,?)",
                (age, weight, height, goal, calories))
    conn.commit()
    conn.close()

def fetch_progress():
    conn = sqlite3.connect("diet.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM user_progress ORDER BY timestamp DESC")
    rows = cur.fetchall()
    conn.close()
    return rows
