# Task API

A simple CRUD API built with Python and FastAPI for managing a to-do list.

This project was created as part of the Backend AI Engineering — Week 2 assignment, **BE-01: Build Your First CRUD API**.

The API demonstrates the four basic CRUD operations:

- **Create** — `POST`
- **Read** — `GET`
- **Update** — `PUT`
- **Delete** — `DELETE`

Tasks are stored in a local SQLite database, so they survive server restarts.

## Quick Start

One command starts the project:

```bash
uvicorn main:app --reload
```

The SQLite database (`tasks.db`) is created automatically on startup — no extra setup is needed. (Just install the dependencies first: `pip install -r requirements.txt`.)

---

## Run Postgres

Start PostgreSQL in Docker (first time):

```bash
docker run --name taskdb -e POSTGRES_PASSWORD=change-me -e POSTGRES_DB=tasks -p 5432:5432 -v taskdata:/var/lib/postgresql -d postgres:18
```

After that, start the existing container with:

```bash
docker start taskdb
```

---

## Features

- Create tasks
- View all tasks
- View a single task
- Update tasks
- Delete tasks
- Input validation
- Appropriate HTTP status codes
- Interactive Swagger UI documentation
- Persistent storage with SQLite (single-file database)
- REST-style API endpoints

---

## Technologies

- Python 3.10+
- FastAPI
- Uvicorn
- SQLite
- Swagger UI / OpenAPI
- Git & GitHub

---

## Project Structure

```text
crud-api/
├── main.py
├── requirements.txt
├── README.md
├── tasks.db                  # auto-created on first run (git-ignored)
└── screenshots 
     ├── full-docs-screenshot.png
     ├── sample_get_tasks_1.png
     ├── sample_get_tasks_2.png
     └── db-browser-screenshot.png 
``` 

---

## Getting Started

### Prerequisites

Make sure you have:

- Python 3.10 or newer
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/jbfermo/crud-api.git
cd crud-api
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the project

One command to start the project:

```bash
uvicorn main:app --reload
```

The `tasks.db` database file is created automatically the first time the app starts, so no further setup is needed.

The API will be available at:

```text
http://localhost:8000
```

Swagger UI is available at:

```text
http://localhost:8000/docs
```

---

# API Endpoints

| Method | Endpoint | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/` | Returns API information | `200` | — |
| GET | `/health` | Checks whether the API is running | `200` | — |
| GET | `/tasks` | Returns all tasks | `200` | — |
| GET | `/tasks/{task_id}` | Returns one task | `200` | `404` |
| POST | `/tasks` | Creates a new task | `201` | `400` |
| PUT | `/tasks/{task_id}` | Updates an existing task | `200` | `400`, `404` |
| DELETE | `/tasks/{task_id}` | Deletes a task | `204` | `404` |

---

# Task Format

Each task has the following structure:

```json
{
  "id": 1,
  "title": "finish book",
  "done": true
}
```

| Field | Type | Description |
|---|---|---|
| `id` | integer | Unique task identifier |
| `title` | string | Task title |
| `done` | boolean | Whether the task is completed |

---

# API Usage

## Get API Information

### `GET /`

```bash
curl -i http://localhost:8000/
```

Example response:

```text
HTTP/1.1 200 OK
```

```json
{
  "name": "Task API",
  "version": "1.0",
  "endpoints": ["/tasks"]
}
```

---

## Health Check

### `GET /health`

```bash
curl -i http://localhost:8000/health
```

Expected response:

```text
HTTP/1.1 200 OK
```

```json
{
  "status": "ok"
}
```

---

# Read Tasks

## Get All Tasks

### `GET /tasks`

```bash
curl -i http://localhost:8000/tasks
```

Expected response:

```text
HTTP/1.1 200 OK
```

Example:

```json
[
  {
    "id": 1,
    "title": "finish book",
    "done": true
  },
  {
    "id": 2,
    "title": "prepare for job interview",
    "done": false
  },
  {
    "id": 3,
    "title": "build crud API",
    "done": false
  }
]
```

---

## Get a Single Task

### `GET /tasks/{task_id}`

```bash
curl -i http://localhost:8000/tasks/2
```

Actual Response:
![Screenshot](screenshots/image.png)

### Task Not Found

```bash
curl -i http://localhost:8000/tasks/99
```

Expected response:

```text
HTTP/1.1 404 Not Found
```

```json
{
  "error": "Task 99 not found"
}
```

---

# Create a Task

## `POST /tasks`

A new task requires a title.

```bash
curl -i -X POST http://localhost:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Buy milk"}'
```

Expected response:

```text
HTTP/1.1 201 Created
```

```json
{
  "id": 4,
  "title": "Buy milk",
  "done": false
}
```

New tasks automatically receive an ID and start with `done: false`.

### Invalid Request

A task without a title returns `400 Bad Request`.

Request:

```json
{}
```

Expected response:

```text
HTTP/1.1 400 Bad Request
```

```json
{
  "error": "Task title is required"
}
```

An empty title is also invalid:

```json
{
  "title": ""
}
```

This also returns:

```text
400 Bad Request
```

---

# Update a Task

## `PUT /tasks/{task_id}`

Example:

```bash
curl -i -X PUT http://localhost:8000/tasks/4 \
-H "Content-Type: application/json" \
-d '{"title":"Buy milk and eggs","done":true}'
```

Expected response:

```text
HTTP/1.1 200 OK
```

```json
{
  "id": 4,
  "title": "Buy milk and eggs",
  "done": true
}
```

### Task Not Found

```bash
curl -i -X PUT http://localhost:8000/tasks/99 \
-H "Content-Type: application/json" \
-d '{"title":"Test"}'
```

Expected response:

```text
HTTP/1.1 404 Not Found
```

```json
{
  "error": "Task 99 not found"
}
```

### Invalid Update

An empty update body:

```json
{}
```

returns:

```text
400 Bad Request
```

An empty title:

```json
{
  "title": ""
}
```

also returns:

```text
400 Bad Request
```

---

# Delete a Task

## `DELETE /tasks/{task_id}`

Example:

```bash
curl -i -X DELETE http://localhost:8000/tasks/4
```

Expected response:

```text
HTTP/1.1 204 No Content
```

A successful delete returns no response body.

### Task Not Found

```bash
curl -i -X DELETE http://localhost:8000/tasks/99
```

Expected response:

```text
HTTP/1.1 404 Not Found
```

```json
{
  "error": "Task 99 not found"
}
```

---

# Complete CRUD Cycle

The complete CRUD cycle can be tested using `curl -i`:

```text
POST /tasks
    ↓
Create a task
    ↓
GET /tasks/{id}
    ↓
Read the task
    ↓
PUT /tasks/{id}
    ↓
Update the task
    ↓
GET /tasks/{id}
    ↓
Verify the update
    ↓
DELETE /tasks/{id}
    ↓
Delete the task
    ↓
GET /tasks/{id}
    ↓
Confirm 404
```

Expected status codes:

```text
Create       → 201 Created
Read         → 200 OK
Update       → 200 OK
Delete       → 204 No Content
Not Found    → 404 Not Found
Invalid Data → 400 Bad Request
```

The full CRUD cycle was tested using both:

1. `curl -i`
2. Swagger UI → **Try it out**

---

# Swagger UI

FastAPI automatically generates interactive API documentation using OpenAPI and Swagger UI.

Open:

```text
http://localhost:8000/docs
```

Swagger UI provides a **Try it out** button for each endpoint, allowing the API to be tested directly from the browser.

The full CRUD cycle was tested through Swagger UI.

## Swagger Screenshots

The full docs:
![Swagger UI](screenshots/full_docs_screenshot.png)

Example: Description for Get Tasks
![Example](screenshots/sample_get_tasks_1.png)
![Example](screenshots/sample_get_tasks_2.png)
---

# HTTP Status Codes

The API uses HTTP status codes to communicate the result of each request.

| Status Code | Meaning | Usage |
|---|---|---|
| `200` | OK | Successful GET and PUT requests |
| `201` | Created | Successfully created a task |
| `204` | No Content | Successfully deleted a task |
| `400` | Bad Request | Invalid or missing task data |
| `404` | Not Found | Task ID does not exist |

---

# Database Storage (SQLite)

Tasks are stored in a local **SQLite** database instead of in memory.

## Why SQLite?

- **Single file** — the entire database lives in one file (`tasks.db`), which is easy to back up, share, and inspect.
- **Zero setup** — SQLite uses Python's built-in `sqlite3` module, so there is no database server to install, configure, or run.
- **Survives restarts** — data is written to disk, so tasks persist even after the server stops, unlike the in-memory version of this project.

## Where the database file lives

The database file is `tasks.db`, located in the project root (`crud-api/tasks.db`).

- It is **created automatically** the first time the app runs (`init_db()` runs on startup).
- It is **git-ignored** (`*.db` in `.gitignore`), so it is *not* committed to Git. Every fresh clone has no `tasks.db`; the API recreates it — and seeds three sample tasks into it — on the first run.
- Deleting `tasks.db` and restarting the server starts over with a clean database.

The table schema:

```sql
CREATE TABLE IF NOT EXISTS tasks (
    id    INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    done  INTEGER NOT NULL DEFAULT 0
);
```

Each request opens a connection to the same `tasks.db` file, so the API and DB Browser for SQLite always read the same data.

---

# Exploring the Database with SQL (Stage 4)


![DB Browser for SQLite with tasks.db open](screenshots/database_screenshot.png)

I opened `tasks.db` in DB Browser for SQLite and ran this query in the Execute SQL tab:

```sql
DELETE FROM tasks WHERE done = 1;
```
![Sql command run on tasks.db](screenshots/sql_query_1.png)

DB Browser reported `1 rows affected`, meaning the only completed task was deleted. 

![Sql table view for command on tasks.db](screenshots/sql_query_1.png)
It may also be observed in the table view on SQLite. 




After clicking **Write Changes**, I ran `GET /tasks` and the API returned an empty list immediately, with no server restart:

```bash
curl.exe -i http://localhost:8000/tasks
```

![Sql table view for command on tasks.db](screenshots/api_return.png)

This shows the API and DB Browser read the same `tasks.db` file, so there is one source of truth.

---

# Testing

The API was tested in two ways.

## 1. Command Line

Using `curl -i` to verify HTTP status codes and API responses.

Example:

```text
$ curl -i http://localhost:8000/tasks/1

HTTP/1.1 200 OK
content-type: application/json
...

{"id":1,"title":"finish book","done":true}
```

## 2. Swagger UI

Using the interactive **Try it out** functionality at:

```text
http://localhost:8000/docs
```

The complete CRUD cycle works through both methods.

---

# Limitations

This is a foundational CRUD API, so it intentionally does not include:

- Authentication
- User accounts
- Pagination
- Advanced filtering
- Production deployment

The main goal is to understand the request → response cycle and the fundamentals of CRUD APIs.

---

# Future Improvements

Possible future improvements include:

- Add user authentication
- Add filtering with query parameters
- Add search
- Add pagination
- Add automated tests
- Deploy the API
- Add AI-powered functionality

---

# Assignment Completion

This project fulfills the requirements for **BE-01 — Build Your First CRUD API**:

- [x] Server runs locally
- [x] GET `/`
- [x] GET `/health`
- [x] GET `/tasks`
- [x] GET `/tasks/{task_id}`
- [x] POST `/tasks`
- [x] PUT `/tasks/{task_id}`
- [x] DELETE `/tasks/{task_id}`
- [x] SQLite persistence
- [x] Correct HTTP status codes
- [x] Input validation
- [x] 404 error handling
- [x] Swagger UI at `/docs`
- [x] Full CRUD tested with `curl -i`
- [x] Full CRUD tested with Swagger UI
- [x] Public GitHub repository
- [x] README documentation
- [x] Swagger screenshot
- [x] Requirements documented in `requirements.txt`
