import sqlite3

DATABASE_NAME = "spam_detector.db"


def get_connection():
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS email_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT NOT NULL,
        message TEXT NOT NULL,
        prediction TEXT NOT NULL,
        confidence REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_prediction(subject, message, prediction, confidence):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO email_history
    (subject,message,prediction,confidence)
    VALUES(?,?,?,?)
    """, (subject, message, prediction, confidence))

    conn.commit()
    conn.close()


def get_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM email_history
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


if __name__ == "__main__":

    create_table()

    print("Database created successfully.")