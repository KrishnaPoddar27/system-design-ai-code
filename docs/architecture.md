# Architecture Notes

## Request flow: create a task

1. A client sends `POST /tasks` with JSON such as `{"title":"Study APIs"}`.
2. `TaskHandler` reads and parses the JSON body.
3. `TaskService` checks that the title is a non-empty string and is not too long.
4. `TaskRepository` inserts the title using a parameterized SQL query.
5. SQLite stores the task and assigns an ID.
6. The API returns the new task as JSON with HTTP status `201`.

## Why separate these parts?

- The handler deals with HTTP.
- The service owns application rules.
- The repository owns SQL and database access.

This is a small example of separation of concerns. It is not the only valid architecture; the right design depends on the project's requirements.
