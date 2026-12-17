
from fastapi import FastAPI

app = FastAPI(title="Alert Service")

alerts = [
    {
        "id": 1,
        "title": "Flood Warning",
        "message": "Heavy rainfall reported in Madhapur",
        "severity": "High",
        "location": "Hyderabad",
        "status": "Active"
    },
    {
        "id": 2,
        "title": "Fire Emergency",
        "message": "Fire rescue operation required",
        "severity": "Critical",
        "location": "Bengaluru",
        "status": "Active"
    },
    {
        "id": 3,
        "title": "Medical Assistance",
        "message": "Medical support available at shelter",
        "severity": "Medium",
        "location": "Chennai",
        "status": "Resolved"
    }
]


@app.get("/")
def home():
    return {"message": "Alert Service is running"}


@app.get("/alerts")
def get_alerts():
    return alerts


@app.get("/alerts/{alert_id}")
def get_alert(alert_id: int):
    for alert in alerts:
        if alert["id"] == alert_id:
            return alert

    return {"error": "Alert not found"}
