# Task API

A CRUD API for a to-do list, built with Python and FastAPI, storing tasks in PostgreSQL. The app and database run together with Docker Compose.

## Run it

You need Git and Docker Desktop (or Podman).

```bash
git clone https://github.com/jbfermo/crud-api.git
cd crud-api
cp .env.example .env
docker compose up
```

The API is at http://localhost:3000 and Swagger UI at http://localhost:3000/docs. The table is created on startup, and three example tasks are seeded when it is empty.

`docker compose down` stops the stack and keeps your data. `docker compose down -v` also deletes the data.

## Configuration

Set these in `.env` (see `.env.example`). `.env` is git-ignored.

| Variable | Purpose |
|---|---|
| `POSTGRES_USER` | Database user |
| `POSTGRES_PASSWORD` | Database password (avoid `@ : / # ? $`, which break the connection URL or Compose substitution) |
| `POSTGRES_DB` | Database name |
| `DATABASE_URL` | Used only when running the app outside Docker; Compose builds its own with host `db` |

The password is applied when the database volume is first created. Changing it later requires `docker compose down -v`.

## Endpoints

| Method | Endpoint | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/` | API information | 200 | |
| GET | `/health` | Health check | 200 | |
| GET | `/tasks` | List tasks | 200 | |
| GET | `/tasks/{id}` | Get one task | 200 | 404 |
| POST | `/tasks` | Create a task | 201 | 400 |
| PUT | `/tasks/{id}` | Update title and/or done | 200 | 400, 404 |
| DELETE | `/tasks/{id}` | Delete a task | 204 | 404 |

A task looks like `{"id": 1, "title": "finish book", "done": true}`. Errors look like `{"error": "Task not found"}`.

## Example request

`![RequestExampe](screenshots/example_request.png)`
This is a sample output of `curl -i http://localhost:3000/tasks`.

## Data in the database

```bash
docker compose exec db psql -U postgres -d tasks -c "\dt" -c "SELECT * FROM tasks;"
```

`![Tasks in Postgres](screenshots/postgres_data.png)`

## Project layout

- `main.py`: routes and validation
- `repository.py`: all database code (parameterized queries)
- `Dockerfile`, `compose.yaml`: the containerized stack
