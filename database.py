
import sqlite3
from datetime import datetime
from pathlib import Path

from paths import DB_PATH

DB_NAME = DB_PATH


def initialize_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS water_intake (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            amount INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_water(amount=250):
    now = datetime.now()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO water_intake (date, time, amount)
        VALUES (?, ?, ?)
    """, (
        now.strftime("%Y-%m-%d"),
        now.strftime("%H:%M:%S"),
        amount
    ))

    conn.commit()
    conn.close()


def get_today_total():
    today = datetime.now().strftime("%Y-%m-%d")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM water_intake
        WHERE date = ?
    """, (today,))

    total = cursor.fetchone()[0]

    conn.close()

    return total


if __name__ == "__main__":
    initialize_database()

    print("Today's water intake:", get_today_total(), "ml")
