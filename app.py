"""HTTP API for the beginner Task Manager project."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse
from database import initialize_database
from task_service import TaskService

service = TaskService()


class TaskHandler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 100_000:
                raise ValueError("Request body is missing or too large")
            return json.loads(self.rfile.read(length))
        except (ValueError, json.JSONDecodeError):
            raise ValueError("Send a valid JSON request body")

    def do_GET(self):
        path = urlparse(self.path).path.rstrip("/")
        if path == "/tasks":
            self.send_json(200, service.list_tasks())
            return
        if path.startswith("/tasks/"):
            task_id = self.get_task_id(path)
            if task_id is None:
                self.send_json(400, {"error": "Task ID must be a positive integer"})
                return
            task = service.get_task(task_id)
            if task is None:
                self.send_json(404, {"error": "Task not found"})
            else:
                self.send_json(200, task)
            return
        self.send_json(404, {"error": "Route not found"})

    def do_POST(self):
        if urlparse(self.path).path.rstrip("/") != "/tasks":
            self.send_json(404, {"error": "Route not found"})
            return
        try:
            data = self.read_json()
            task = service.create_task(data.get("title") if isinstance(data, dict) else None)
            self.send_json(201, task)
        except ValueError as error:
            self.send_json(400, {"error": str(error)})

    def do_PATCH(self):
        path = urlparse(self.path).path.rstrip("/")
        task_id = self.get_task_id(path)
        if task_id is None:
            self.send_json(400, {"error": "Use /tasks/<positive-id>"})
            return
        try:
            data = self.read_json()
            if not isinstance(data, dict) or not isinstance(data.get("completed"), bool):
                raise ValueError("'completed' must be true or false")
            task = service.set_completed(task_id, data["completed"])
            if task is None:
                self.send_json(404, {"error": "Task not found"})
            else:
                self.send_json(200, task)
        except ValueError as error:
            self.send_json(400, {"error": str(error)})

    def do_DELETE(self):
        path = urlparse(self.path).path.rstrip("/")
        task_id = self.get_task_id(path)
        if task_id is None:
            self.send_json(400, {"error": "Use /tasks/<positive-id>"})
            return
        if service.delete_task(task_id):
            self.send_json(200, {"message": "Task deleted"})
        else:
            self.send_json(404, {"error": "Task not found"})

    @staticmethod
    def get_task_id(path):
        try:
            prefix, value = path.rsplit("/", 1)
            task_id = int(value)
            return task_id if prefix == "/tasks" and task_id > 0 else None
        except (ValueError, TypeError):
            return None

    def log_message(self, format, *args):
        # Keep the default server request log visible in the terminal.
        super().log_message(format, *args)


if __name__ == "__main__":
    initialize_database()
    print("Task Manager API running at http://localhost:8000")
    HTTPServer(("localhost", 8000), TaskHandler).serve_forever()
