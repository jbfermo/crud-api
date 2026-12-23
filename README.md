# Task API with Supabase Auth

A FastAPI app with a to-do CRUD API stored in PostgreSQL, plus sign up, log in, log out and protected routes using Supabase Auth. The app and database run together with Docker Compose.

## Setup

You need Git, Docker Desktop (or Podman) and a free Supabase project.

1. In Supabase, turn off **Authentication → Sign In / Providers → Email → Confirm email** (for this practice project only).
2. Clone the branch and create your `.env`:

```bash
git clone -b a4-auth https://github.com/jbfermo/crud-api.git
cd crud-api
cp .env.example .env
```

3. In `.env`, set your Supabase URL and publishable key.

## Run it

```bash
docker compose up --build
```

The API is at http://localhost:3000 and Swagger UI at http://localhost:3000/docs. The table is created on startup, and three example tasks are seeded when it is empty.

`docker compose down` stops the stack and keeps your data. `docker compose down -v` also deletes the data.

## Configuration

`.env` is git-ignored.

| Variable | Purpose |
|---|---|
| `POSTGRES_USER` | Database user |
| `POSTGRES_PASSWORD` | Database password (avoid `@ : / # ? $`) |
| `POSTGRES_DB` | Database name |
| `DATABASE_URL` | Used only when running the app outside Docker |
| `SUPABASE_URL` | Your Supabase project URL |
| `SUPABASE_KEY` | Publishable key, never a secret or service_role key |
| `PORT` | 3000 (the run commands set this port directly) |

The database password is applied when the volume is first created. Changing it later requires `docker compose down -v`.

## Auth endpoints

| Method | Endpoint | Auth | Success | Errors |
|---|---|---|---|---|
| POST | `/auth/signup` | None | 201 | 400 |
| POST | `/auth/login` | None | 200 | 400, 401 |
| POST | `/auth/logout` | Bearer token | 204 | 401 |
| GET | `/protected/profile` | Bearer token | 200 | 401 |
| GET | `/protected/dashboard` | Bearer token | 200 | 401 |
| GET | `/public/info` | None | 200 | |

A token is rejected after logout because the server checks it with Supabase on every request.

## Task endpoints

These do not require login.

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

## Swagger UI

![Swagger UI with locked routes](screenshots/swagger_auth.png)

## Example request

Sample output of `curl -i http://localhost:3000/tasks`:

![Example request](screenshots/example_request.png)

## Data in the database

```bash
docker compose exec db psql -U postgres -d tasks -c "\dt" -c "SELECT * FROM tasks;"
```

![Tasks in Postgres](screenshots/postgres_data.png)

## Project layout

- `main.py`: app setup and task routes
- `repository.py`: all task database code (parameterized queries)
- `supabase_client.py`: Supabase connection
- `auth.py`: signup, login and logout
- `guard.py`: reusable token check
- `gates.py`: public and protected routes
- `Dockerfile`, `compose.yaml`: the containerized stack