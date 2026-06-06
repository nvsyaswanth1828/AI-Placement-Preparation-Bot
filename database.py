import sqlite3

def create_table():
    conn = sqlite3.connect("placement_bot.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        answer TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_chat(question, answer):
    conn = sqlite3.connect("placement_bot.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chats(question, answer) VALUES (?, ?)",
        (question, answer)
    )

    conn.commit()
    conn.close()


def get_chats():
    conn = sqlite3.connect("placement_bot.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT question, answer FROM chats ORDER BY id DESC"
    )

    chats = cursor.fetchall()

    conn.close()

    return [
        {"question": q, "answer": a}
        for q, a in chats
    ]