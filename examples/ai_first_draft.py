"""Intentionally weak example for code-review practice. Do not use in an app."""
import sqlite3


def find_task_by_title(user_title):
    connection = sqlite3.connect("tasks.db")
    # PROBLEM: joining untrusted input into SQL can allow SQL injection.
    query = "SELECT * FROM tasks WHERE title = '" + user_title + "'"
    result = connection.execute(query).fetchall()
    connection.close()
    return result
