"""Unit tests for TaskService using a temporary in-memory repository."""
import unittest
from task_service import TaskService


class FakeRepository:
    def __init__(self):
        self.tasks = []
        self.next_id = 1

    def list_all(self):
        return self.tasks

    def find_by_id(self, task_id):
        return next((task for task in self.tasks if task["id"] == task_id), None)

    def create(self, title):
        task = {"id": self.next_id, "title": title, "completed": False}
        self.next_id += 1
        self.tasks.append(task)
        return task

    def set_completed(self, task_id, completed):
        task = self.find_by_id(task_id)
        if task:
            task["completed"] = completed
        return task

    def delete(self, task_id):
        task = self.find_by_id(task_id)
        if task is None:
            return False
        self.tasks.remove(task)
        return True


class TaskServiceTests(unittest.TestCase):
    def setUp(self):
        self.repository = FakeRepository()
        self.service = TaskService(self.repository)

    def test_create_task_trims_title(self):
        task = self.service.create_task("  Learn APIs  ")
        self.assertEqual(task["title"], "Learn APIs")
        self.assertFalse(task["completed"])

    def test_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            self.service.create_task("   ")

    def test_rejects_long_title(self):
        with self.assertRaises(ValueError):
            self.service.create_task("x" * 121)

    def test_update_completion(self):
        task = self.service.create_task("Write tests")
        updated = self.service.set_completed(task["id"], True)
        self.assertTrue(updated["completed"])

    def test_delete_task(self):
        task = self.service.create_task("Delete me")
        self.assertTrue(self.service.delete_task(task["id"]))
        self.assertIsNone(self.service.get_task(task["id"]))


if __name__ == "__main__":
    unittest.main()
