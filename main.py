from fastapi import FastAPI
from fastapi.responses import JSONResponse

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

@app.get("/")
def read_root():
    return {"name": "Task API",
            "version": "1.0.0",
            "endpoints": ["/tasks"]}


@app.get("/health")
def health_check():
    return {"status": "ok"} 

@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = next((task for task in tasks if task["id"] == task_id), None)
    if task:
        return task
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})    