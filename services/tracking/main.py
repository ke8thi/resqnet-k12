from fastapi import FastAPI

app = FastAPI(title="Tracking Service")

tracking_data = [
    {
        "id": 1,
        "team_id": 1,
        "incident_id": 1,
        "location": "Madhapur, Hyderabad",
        "latitude": 17.4483,
        "longitude": 78.3915,
        "status": "Moving"
    },
    {
        "id": 2,
        "team_id": 2,
        "incident_id": 2,
        "location": "Whitefield, Bengaluru",
        "latitude": 12.9698,
        "longitude": 77.7500,
        "status": "On Site"
    },
    {
        "id": 3,
        "team_id": 3,
        "incident_id": 3,
        "location": "T Nagar, Chennai",
        "latitude": 13.0418,
        "longitude": 80.2341,
        "status": "Returning"
    }
]


@app.get("/")
def home():
    return {"message": "Tracking Service is running"}


@app.get("/tracking")
def get_tracking():
    return tracking_data


@app.get("/tracking/{tracking_id}")
def get_tracking_by_id(tracking_id: int):
    for item in tracking_data:
        if item["id"] == tracking_id:
            return item

    return {"error": "Tracking record not found"}
