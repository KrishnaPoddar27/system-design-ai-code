"""Business rules for task operations."""
from repository import TaskRepository


class TaskService:
    def __init__(self, repository=None):
        self.repository = repository or TaskRepository()

    def list_tasks(self):
        return self.repository.list_all()

    def get_task(self, task_id):
        return self.repository.find_by_id(task_id)

    def create_task(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title is required")
        if len(title.strip()) > 120:
            raise ValueError("Title must be 120 characters or fewer")
        return self.repository.create(title.strip())

    def set_completed(self, task_id, completed):
        if not isinstance(completed, bool):
            raise ValueError("Completed must be true or false")
        return self.repository.set_completed(task_id, completed)

    def delete_task(self, task_id):
        return self.repository.delete(task_id)
