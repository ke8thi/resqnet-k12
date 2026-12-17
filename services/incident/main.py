from fastapi import FastAPI

app = FastAPI(title="Incident Service")

incidents = [
    {
        "id": 1,
        "type": "Flood",
        "location": "Hyderabad",
        "severity": "High",
        "status": "Active"
    },
    {
        "id": 2,
        "type": "Fire",
        "location": "Bengaluru",
        "severity": "Critical",
        "status": "Responding"
    },
    {
        "id": 3,
        "type": "Road Accident",
        "location": "Chennai",
        "severity": "Medium",
        "status": "Resolved"
    }
]


@app.get("/")
def home():
    return {"message": "Incident Service is running"}


@app.get("/incidents")
def get_incidents():
    return incidents


@app.get("/incidents/{incident_id}")
def get_incident(incident_id: int):
    for incident in incidents:
        if incident["id"] == incident_id:
            return incident

    return {"error": "Incident not found"}
