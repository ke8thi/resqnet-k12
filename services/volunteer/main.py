from fastapi import FastAPI

app = FastAPI(title="Volunteer Service")

volunteers = [
    {
        "id": 1,
        "name": "Ananya",
        "phone": "9876543210",
        "skill": "First Aid",
        "location": "Hyderabad",
        "status": "Available"
    },
    {
        "id": 2,
        "name": "Kiran",
        "phone": "8765432109",
        "skill": "Driving",
        "location": "Bengaluru",
        "status": "Assigned"
    },
    {
        "id": 3,
        "name": "Meera",
        "phone": "7654321098",
        "skill": "Food Distribution",
        "location": "Chennai",
        "status": "Available"
    }
]


@app.get("/")
def home():
    return {"message": "Volunteer Service is running"}


@app.get("/volunteers")
def get_volunteers():
    return volunteers


@app.get("/volunteers/{volunteer_id}")
def get_volunteer(volunteer_id: int):
    for volunteer in volunteers:
        if volunteer["id"] == volunteer_id:
            return volunteer

    return {"error": "Volunteer not found"}
