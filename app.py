print("Welcome to Task Tracker API")

tasks = [
    {"id": 1, "task": "Complete Assignment", "status": "Pending"},
    {"id": 2, "task": "Learn FastAPI", "status": "Completed"},
    {"id": 3, "task": "Practice Git", "status": "Pending"}
]

def filter_tasks(status):
    return [task for task in tasks if task["status"] == status]

print("Pending Tasks:")
print(filter_tasks("Pending"))