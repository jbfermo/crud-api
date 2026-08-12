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
    return tasks

@app.get("/tasks/{task_id}", description="Retrieves a specific task by its ID")
def get_a_task(task_id: int):
    task = next((task for task in tasks if task["id"] == task_id), None)
    if task:
        return task
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})  

@app.post("/tasks", status_code=201, description="Creates a new task")
def create_task(task: dict):
    if "title" not in task or not task["title"].strip():
        return JSONResponse(status_code=400, content={"error": "Task title is required"})

    new_id = max(task["id"] for task in tasks) + 1

    new_task = {
        "id": new_id,
        "title": task.get("title"),
        "done": False
    }
    tasks.append(new_task)
    return new_task  

@app.put("/tasks/{task_id}", description="Updates an existing task")
def update_task(task_id: int, task: dict):
    for i, t in enumerate(tasks):

        if not task:
            return JSONResponse(status_code=400, content={"error": "No data provided for update"})

        # Title was provided but is empty
        if "title" in task and (
            not isinstance(task["title"], str)
            or not task["title"].strip()
        ):
            return JSONResponse(
                status_code=400,
                content={"error": "Task title cannot be empty"}
            )
                                                          
        if t["id"] == task_id:
            if "title" in task:
                t["title"] = task["title"]
            if "done" in task:
                t["done"] = task["done"]
            tasks[i] = t
            return t
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.delete("/tasks/{task_id}", description="Deletes a specific task by its ID")
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:

        
            del tasks[i]
            return JSONResponse(status_code=204, content={"message": f"Task {task_id} deleted"})
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})  