from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import request_validation_exception_handler
import sqlite3
from fastapi.responses import JSONResponse, Response
import repository


#path to the database file
DB_file = "tasks.db"

def get_connection():
    conn = sqlite3.connect(DB_file)
    conn.row_factory = sqlite3.Row
    return conn 
    
def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id    INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                done  INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO tasks (title,done) VALUES (?, ?)",
                [
                    ("finish book", 1),
                    ("prepare for job interview", 0),
                    ("build crud API", 0),
                ],
            )
    conn.close()


init_db()
repository.init_db()


app = FastAPI(
    title="Task API",
    version="1.0",
)

tasks = [
    {
        "id": 1, 
        "title": "finish book",
        "done": "true"
    },
    {
        "id": 2,
        "title": "prepare for job interview",
        "done": "false"
    },
    {
        "id": 3,
        "title": "build crud API",
        "done": "false"
    }
]

@app.get("/", description="Returns basic information about the API")
def read_root():
    return {"name": "Task API",
            "version": "1.0.0",
            "endpoints": ["/tasks"]}


@app.get("/health", description="Checks whether the API is running and healthy")
def health_check():
    return {"status": "ok"} 

#Turn database row into a dictionary, converting done (0/1) to a boolean    
def row_to_task(row):
    return {"id": row["id"], "title": row["title"], "done": bool(row["done"])}

@app.get("/tasks", description="Retrieves all tasks")
def get_tasks():
    #return tasks
    conn = get_connection()
    rows = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return [row_to_task(row) for row in rows]

@app.get("/tasks/{task_id}", description="Retrieves a specific task by its ID")
def get_a_task(task_id: int):
    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    if row is None:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return row_to_task(row)

@app.post("/tasks", status_code=201, description="Creates a new task")
def create_task(task: dict):
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code=400, content={"error": "Task title is required"})

    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO tasks (title, done) VALUES (?, ?)", (title, 0)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return {"id": new_id, "title":title, "done": False}

@app.put("/tasks/{task_id}", description="Updates an existing task")
def update_task(task_id: int, task: dict):


    if not task:
        return JSONResponse(status_code=400, content={"error": "No data provided for update"})

    # Title was provided but is empty
    if "title" in task and (not isinstance(task["title"], str) or not task["title"].strip()):
            return JSONResponse(
                status_code=400,
                content={"error": "Task title cannot be empty"}
            )

    if "done" in task and not isinstance(task["done"], bool):
        return JSONResponse(status_code=400, content={"error": "Task done must be true or false"})

    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if row is None:
        conn.close()
        return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

    #Keep current value for any field that request didn't send
    new_title = task.get("title", row["title"])
    new_done = int(task["done"]) if "done" in task else row["done"]

    conn.execute(
        "UPDATE tasks SET title = ?, done = ? WHERE id = ?",
        (new_title, new_done, task_id),
    )
    conn.commit()
    conn.close()

    return {"id": task_id, "title": new_title, "done": bool(new_done)}
                                        

@app.delete("/tasks/{task_id}", description="Deletes a specific task by its ID")
def delete_task(task_id: int):
    conn = get_connection()
    cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return Response(status_code=204)