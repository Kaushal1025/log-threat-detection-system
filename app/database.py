import sqlite3

def init_db():
    conn = sqlite3.connect("threats.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS threats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT,
            severity TEXT,
            log TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_threat(threat):
    conn = sqlite3.connect("threats.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO threats (type, severity, log)
        VALUES (?, ?, ?)
    """, (
        threat["type"],
        threat["severity"],
        threat["log"]
    ))

    conn.commit()
    conn.close()


def get_all_threats():
    conn = sqlite3.connect("threats.db")
    cursor = conn.cursor()

    cursor.execute("SELECT type, severity, log FROM threats")
    threats = cursor.fetchall()

    conn.close()
    return threats