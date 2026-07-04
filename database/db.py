import sqlite3

conn = sqlite3.connect("database/incidents.db", check_same_thread=False)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS incidents(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pod TEXT,
    status TEXT,
    severity TEXT,
    analysis TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


def save_db(pod, status, severity, analysis):

    cursor.execute("""
    INSERT INTO incidents
    (pod,status,severity,analysis)
    VALUES(?,?,?,?)
    """, (pod, status, severity, analysis))

    conn.commit()


def get_all():

    cursor.execute("""
    SELECT * FROM incidents
    ORDER BY id DESC
    """)

    return cursor.fetchall()