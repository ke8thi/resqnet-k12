
from fastapi import FastAPI

app = FastAPI(title="User Service")

users = [
    {
        "id": 1,
        "name": "Arjun",
        "role": "Admin",
        "phone": "9876543210",
        "status": "Active"
    },
    {
        "id": 2,
        "name": "Priya",
        "role": "Volunteer",
        "phone": "8765432109",
        "status": "Active"
    },
    {
        "id": 3,
        "name": "Rahul",
        "role": "Rescue Coordinator",
        "phone": "7654321098",
        "status": "Inactive"
    }
]


@app.get("/")
def home():
    return {"message": "User Service is running"}


@app.get("/users")
def get_users():
    return users


@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user

    return {"error": "User not found"}
