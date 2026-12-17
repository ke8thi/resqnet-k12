
from fastapi import FastAPI

app = FastAPI(title="Assignment Service")

assignments = [
    {
        "id": 1,
        "incident_id": 1,
        "team_id": 1,
        "task": "Flood rescue operation",
        "location": "Madhapur, Hyderabad",
        "status": "Assigned"
    },
    {
        "id": 2,
        "incident_id": 2,
        "team_id": 2,
        "task": "Fire emergency response",
        "location": "Whitefield, Bengaluru",
        "status": "In Progress"
    },
    {
        "id": 3,
        "incident_id": 3,
        "team_id": 3,
        "task": "Medical assistance",
        "location": "T Nagar, Chennai",
        "status": "Completed"
    }
]


@app.get("/")
def home():
    return {"message": "Assignment Service is running"}


@app.get("/assignments")
def get_assignments():
    return assignments


@app.get("/assignments/{assignment_id}")
def get_assignment(assignment_id: int):
    for assignment in assignments:
        if assignment["id"] == assignment_id:
            return assignment

    return {"error": "Assignment not found"}
