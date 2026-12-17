from fastapi import FastAPI

app = FastAPI(title="Report Service")

reports = [
    {
        "id": 1,
        "incident_id": 1,
        "title": "Flood Response Report",
        "location": "Madhapur, Hyderabad",
        "teams_deployed": 2,
        "people_rescued": 15,
        "status": "Completed"
    },
    {
        "id": 2,
        "incident_id": 2,
        "title": "Fire Emergency Report",
        "location": "Whitefield, Bengaluru",
        "teams_deployed": 3,
        "people_rescued": 8,
        "status": "In Progress"
    },
    {
        "id": 3,
        "incident_id": 3,
        "title": "Medical Assistance Report",
        "location": "T Nagar, Chennai",
        "teams_deployed": 1,
        "people_rescued": 5,
        "status": "Completed"
    }
]


@app.get("/")
def home():
    return {"message": "Report Service is running"}


@app.get("/reports")
def get_reports():
    return reports


@app.get("/reports/{report_id}")
def get_report(report_id: int):
    for report in reports:
        if report["id"] == report_id:
            return report

    return {"error": "Report not found"}
