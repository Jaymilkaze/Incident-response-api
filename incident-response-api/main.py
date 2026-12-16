from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="Incident Response API", description="Simple API for managing security incident tickets")

# In-memory storage
incidents = []

class IncidentCreate(BaseModel):
    title: str
    description: str
    severity: str  # low, medium, high, critical
    reporter: str

class Incident(IncidentCreate):
    id: str
    status: str = "open"
    created_at: str

@app.get("/")
def root():
    return {"message": "Incident Response API is running", "docs": "/docs"}

@app.post("/incidents", response_model=Incident)
def create_incident(incident: IncidentCreate):
    new_incident = Incident(
        id=str(uuid.uuid4())[:8],
        title=incident.title,
        description=incident.description,
        severity=incident.severity,
        reporter=incident.reporter,
        created_at=datetime.utcnow().isoformat()
    )
    incidents.append(new_incident)
    return new_incident

@app.get("/incidents", response_model=List[Incident])
def list_incidents(status: Optional[str] = None):
    if status:
        return [i for i in incidents if i.status == status]
    return incidents

@app.get("/incidents/{incident_id}", response_model=Incident)
def get_incident(incident_id: str):
    for i in incidents:
        if i.id == incident_id:
            return i
    raise HTTPException(status_code=404, detail="Incident not found")

@app.patch("/incidents/{incident_id}/status")
def update_status(incident_id: str, status: str):
    for i in incidents:
        if i.id == incident_id:
            i.status = status
            return {"message": "Status updated", "incident": i}
    raise HTTPException(status_code=404, detail="Incident not found")
