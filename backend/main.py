from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Task Management API")

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----- DATA MODEL -----

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False


tasks: List[Task] = []
task_id_counter = 1

# ----- ROUTES -----

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks


@app.post("/tasks", response_model=Task)
def create_task(title: str):
    global task_id_counter
    task = Task(id=task_id_counter, title=title)
    tasks.append(task)
    task_id_counter += 1
    return task


@app.put("/tasks/{task_id}", response_model=Task)
def toggle_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            task.completed = not task.completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks
    tasks = [task for task in tasks if task.id != task_id]
    return {"message": "Task deleted"}
