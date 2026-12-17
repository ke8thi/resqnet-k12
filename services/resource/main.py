
from fastapi import FastAPI

app = FastAPI(title="Resource Service")

resources = [
    {
        "id": 1,
        "name": "Ambulance",
        "category": "Medical",
        "quantity": 5,
        "location": "Hyderabad",
        "status": "Available"
    },
    {
        "id": 2,
        "name": "Rescue Boat",
        "category": "Rescue",
        "quantity": 3,
        "location": "Bengaluru",
        "status": "In Use"
    },
    {
        "id": 3,
        "name": "Medical Kit",
        "category": "Medical",
        "quantity": 20,
        "location": "Chennai",
        "status": "Available"
    }
]


@app.get("/")
def home():
    return {"message": "Resource Service is running"}


@app.get("/resources")
def get_resources():
    return resources


@app.get("/resources/{resource_id}")
def get_resource(resource_id: int):
    for resource in resources:
        if resource["id"] == resource_id:
            return resource

    return {"error": "Resource not found"}
