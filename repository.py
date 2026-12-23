"""All database code lives here. The routes never see SQL."""
import os

from importlib import import_module

psycopg = import_module("psycopg")
dict_row = import_module("psycopg.rows").dict_row
from dotenv import load_dotenv

load_dotenv()  # reads .env when running outside Docker; real env vars win
DATABASE_URL = os.environ["DATABASE_URL"]


# --- Stage 1: connect, create, seed ---

def get_connection():
    # Used as `with get_connection() as conn:` it commits (or rolls back) and closes
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id    SERIAL PRIMARY KEY,
                title TEXT NOT NULL,
                done  BOOLEAN NOT NULL DEFAULT FALSE
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) AS n FROM tasks").fetchone()["n"]
        if count == 0:
            conn.cursor().executemany(
                "INSERT INTO tasks (title, done) VALUES (%s, %s)",
                [
                    ("finish book", True),
                    ("prepare for job interview", False),
                    ("build crud API", False),
                ],
            )


# --- Stage 2: read ---

def list_tasks():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM tasks ORDER BY id").fetchall()


def get_task(task_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM tasks WHERE id = %s", (task_id,)).fetchone()


# --- Stage 3: create, update, delete ---

def create_task(title):
    with get_connection() as conn:
        return conn.execute(
            "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING *",
            (title, False),
        ).fetchone()


def update_task(task_id, title=None, done=None):
    with get_connection() as conn:
        return conn.execute(
            """
            UPDATE tasks
            SET title = COALESCE(%s, title), done = COALESCE(%s, done)
            WHERE id = %s
            RETURNING *
            """,
            (title, done, task_id),
        ).fetchone()


def delete_task(task_id):
    with get_connection() as conn:
        return conn.execute("DELETE FROM tasks WHERE id = %s", (task_id,)).rowcount > 0
