from fastapi import FastAPI

app = FastAPI()

tasks = [
    {"id": 1, "task": "Complete Assignment", "status": "Pending"},
    {"id": 2, "task": "Learn FastAPI", "status": "Completed"},
    {"id": 3, "task": "Practice Git", "status": "Pending"}
]


def filter_tasks(status):
    return [task for task in tasks if task["status"] == status]


@app.get("/")
def home():
    return {"message": "Welcome to Task Tracker API"}


@app.get("/tasks")
def get_tasks(status: str = None):
    if status:
        return filter_tasks(status)

    return tasks