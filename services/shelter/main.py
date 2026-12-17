from fastapi import FastAPI

app = FastAPI(title="Shelter Service")

shelters = [
    {
        "id": 1,
        "name": "Madhapur Relief Center",
        "location": "Hyderabad",
        "capacity": 100,
        "occupied": 65,
        "available_beds": 35,
        "status": "Open"
    },
    {
        "id": 2,
        "name": "Whitefield Community Hall",
        "location": "Bengaluru",
        "capacity": 150,
        "occupied": 120,
        "available_beds": 30,
        "status": "Open"
    },
    {
        "id": 3,
        "name": "T Nagar Relief Camp",
        "location": "Chennai",
        "capacity": 80,
        "occupied": 80,
        "available_beds": 0,
        "status": "Full"
    }
]


@app.get("/")
def home():
    return {"message": "Shelter Service is running"}


@app.get("/shelters")
def get_shelters():
    return shelters


@app.get("/shelters/{shelter_id}")
def get_shelter(shelter_id: int):
    for shelter in shelters:
        if shelter["id"] == shelter_id:
            return shelter

    return {"error": "Shelter not found"}
