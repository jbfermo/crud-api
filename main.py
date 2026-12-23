from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.responses import JSONResponse, Response
from fastapi import HTTPException

import repository
import supabase_client
import auth
import gates

@asynccontextmanager
async def lifespan(app: FastAPI):
    repository.init_db()
    supabase_client.check_connection()
    print("Server running and connected to Supabase")
    yield

app = FastAPI(
    title="Task API",
    version="1.0",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(gates.router)

@app.exception_handler(HTTPException)
async def http_error(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

# A missing or non-object JSON body is a 400, not FastAPI's default 422
@app.exception_handler(RequestValidationError)
async def invalid_request(request: Request, exc: RequestValidationError):
    if any(error["loc"][0] == "body" for error in exc.errors()):
        return JSONResponse(status_code=400, content={"error": "Invalid request body"})
    return await request_validation_exception_handler(request, exc)


def not_found():
    return JSONResponse(status_code=404, content={"error": "Task not found"})


@app.get("/", description="Returns basic information about the API")
def read_root():
    return {"name": "Task API",
            "version": "1.0.0",
            "endpoints": ["/tasks"]}


@app.get("/health", description="Checks whether the API is running and healthy")
def health_check():
    return {"status": "ok"} 

@app.get("/tasks", description="Retrieves all tasks")
def get_tasks():
    return repository.list_tasks()

@app.get("/tasks/{task_id}", description="Retrieves a specific task by its ID")
def get_a_task(task_id: int):
    task = repository.get_task(task_id)
    if task is None:
        return not_found()
    return task

@app.post("/tasks", status_code=201, description="Creates a new task")
def create_task(task: dict):
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code=400, content={"error": "Task title is required"})

    return repository.create_task(title)

@app.put("/tasks/{task_id}", description="Updates an existing task")
def update_task(task_id: int, task: dict):
    if not task:
        return JSONResponse(status_code=400, content={"error": "No data provided for update"})

    # Title was provided but is empty
    if "title" in task and (not isinstance(task["title"], str) or not task["title"].strip()):
        return JSONResponse(status_code=400, content={"error": "Task title cannot be empty"})

    if "done" in task and not isinstance(task["done"], bool):
        return JSONResponse(status_code=400, content={"error": "Task done must be true or false"})

    # A field that wasn't sent stays None, and the repository keeps its current value
    updated = repository.update_task(task_id, task.get("title"), task.get("done"))
    if updated is None:
        return not_found()
    return updated


@app.delete("/tasks/{task_id}", description="Deletes a specific task by its ID")
def delete_task(task_id: int):
    if not repository.delete_task(task_id):
        return not_found()
    return Response(status_code=204)
