"""Safer version of the query shown in ai_first_draft.py."""
import sqlite3


def find_task_by_title(user_title):
    # Parameterized SQL keeps user input separate from SQL instructions.
    with sqlite3.connect("tasks.db") as connection:
        return connection.execute(
            "SELECT * FROM tasks WHERE title = ?",
            (user_title,)
        ).fetchall()
