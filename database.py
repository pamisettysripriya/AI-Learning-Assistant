import sqlite3

DB_NAME = "learning.db"


def create_table():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS topics (
        topic TEXT PRIMARY KEY,
        explanation TEXT,
        score INTEGER,
        total INTEGER
    )
    """)

    conn.commit()
    conn.close()


def save_topic(topic, explanation):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO topics(topic, explanation)
    VALUES (?, ?)
    """, (topic, explanation))

    conn.commit()
    conn.close()


def update_progress(topic, score, total):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE topics
    SET score = ?, total = ?
    WHERE topic = ?
    """, (score, total, topic))

    conn.commit()
    conn.close()


def get_topics():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT topic FROM topics")

    rows = cursor.fetchall()

    conn.close()

    return [r[0] for r in rows]


def get_topic_data(topic):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT explanation, score, total
    FROM topics
    WHERE topic = ?
    """, (topic,))

    row = cursor.fetchone()

    conn.close()

    return row