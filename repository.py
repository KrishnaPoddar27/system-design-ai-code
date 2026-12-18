"""Database operations for tasks."""
from database import connect


class TaskRepository:
    def list_all(self):
        with connect() as connection:
            rows = connection.execute(
                "SELECT id, title, completed FROM tasks ORDER BY id"
            ).fetchall()
            return [self._to_dict(row) for row in rows]

    def find_by_id(self, task_id):
        with connect() as connection:
            row = connection.execute(
                "SELECT id, title, completed FROM tasks WHERE id = ?",
                (task_id,)
            ).fetchone()
            return self._to_dict(row) if row else None

    def create(self, title):
        with connect() as connection:
            cursor = connection.execute(
                "INSERT INTO tasks (title) VALUES (?)",
                (title,)
            )
            task_id = cursor.lastrowid
        return self.find_by_id(task_id)

    def set_completed(self, task_id, completed):
        with connect() as connection:
            cursor = connection.execute(
                "UPDATE tasks SET completed = ? WHERE id = ?",
                (int(completed), task_id)
            )
            if cursor.rowcount == 0:
                return None
        return self.find_by_id(task_id)

    def delete(self, task_id):
        with connect() as connection:
            cursor = connection.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )
            return cursor.rowcount > 0

    @staticmethod
    def _to_dict(row):
        return {
            "id": row["id"],
            "title": row["title"],
            "completed": bool(row["completed"])
        }
