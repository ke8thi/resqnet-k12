
from fastapi import FastAPI

app = FastAPI(title="Location Service")

locations = [
    {
        "id": 1,
        "name": "Madhapur",
        "city": "Hyderabad",
        "latitude": 17.4483,
        "longitude": 78.3915,
        "type": "Emergency Zone"
    },
    {
        "id": 2,
        "name": "Whitefield",
        "city": "Bengaluru",
        "latitude": 12.9698,
        "longitude": 77.7500,
        "type": "Rescue Zone"
    },
    {
        "id": 3,
        "name": "T Nagar",
        "city": "Chennai",
        "latitude": 13.0418,
        "longitude": 80.2341,
        "type": "Shelter Zone"
    }
]


@app.get("/")
def home():
    return {"message": "Location Service is running"}


@app.get("/locations")
def get_locations():
    return locations


@app.get("/locations/{location_id}")
def get_location(location_id: int):
    for location in locations:
        if location["id"] == location_id:
            return location

    return {"error": "Location not found"}
