import sqlite3
from datetime import datetime
from pathlib import Path


DATABASE_PATH = Path("database") / "learning_buddy.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS learning_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            activity TEXT NOT NULL,
            score INTEGER,
            total_questions INTEGER,
            created_at TEXT NOT NULL
        )
        """
    )

    connection.commit()
    connection.close()


def save_learning_activity(
    topic,
    difficulty,
    activity,
    score=None,
    total_questions=None
):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO learning_history (
            topic,
            difficulty,
            activity,
            score,
            total_questions,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            topic,
            difficulty,
            activity,
            score,
            total_questions,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    connection.commit()
    connection.close()


def get_learning_history():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            id,
            topic,
            difficulty,
            activity,
            score,
            total_questions,
            created_at
        FROM learning_history
        ORDER BY id DESC
        """
    )

    history = cursor.fetchall()

    connection.close()

    return history