from fastapi import FastAPI

app = FastAPI(title="Analytics Service")

analytics = {
    "total_incidents": 3,
    "active_incidents": 2,
    "resolved_incidents": 1,
    "total_teams": 3,
    "available_teams": 2,
    "total_resources": 28,
    "people_rescued": 28,
    "incidents_by_severity": {
        "Critical": 1,
        "High": 1,
        "Medium": 1
    },
    "incidents_by_location": {
        "Hyderabad": 1,
        "Bengaluru": 1,
        "Chennai": 1
    }
}


@app.get("/")
def home():
    return {"message": "Analytics Service is running"}


@app.get("/analytics")
def get_analytics():
    return analytics


@app.get("/analytics/incidents")
def get_incident_analytics():
    return {
        "total": analytics["total_incidents"],
        "active": analytics["active_incidents"],
        "resolved": analytics["resolved_incidents"],
        "by_severity": analytics["incidents_by_severity"]
    }


@app.get("/analytics/teams")
def get_team_analytics():
    return {
        "total": analytics["total_teams"],
        "available": analytics["available_teams"]
    }
