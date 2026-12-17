
from fastapi import FastAPI

app = FastAPI(title="Rescue Team Service")

teams = [
    {
        "id": 1,
        "name": "Alpha Team",
        "members": 5,
        "specialization": "Flood Rescue",
        "location": "Hyderabad",
        "status": "Available"
    },
    {
        "id": 2,
        "name": "Bravo Team",
        "members": 4,
        "specialization": "Fire Rescue",
        "location": "Bengaluru",
        "status": "On Duty"
    },
    {
        "id": 3,
        "name": "Charlie Team",
        "members": 6,
        "specialization": "Medical Support",
        "location": "Chennai",
        "status": "Available"
    }
]


@app.get("/")
def home():
    return {"message": "Rescue Team Service is running"}


@app.get("/teams")
def get_teams():
    return teams


@app.get("/teams/{team_id}")
def get_team(team_id: int):
    for team in teams:
        if team["id"] == team_id:
            return team

    return {"error": "Team not found"}
