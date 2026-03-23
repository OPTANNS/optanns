# services/database.py

import sqlite3


def get_connection():
    return sqlite3.connect("optans.db")


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS decisions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        product_id TEXT,
        final_price REAL,
        dynamic_decision TEXT,
        promo_decision TEXT,
        tradeoff_decision TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_decision(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO decisions (
        timestamp,
        product_id,
        final_price,
        dynamic_decision,
        promo_decision,
        tradeoff_decision
    ) VALUES (?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()