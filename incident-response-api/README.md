# Incident Response API

Lightweight FastAPI backend for creating and managing security incident tickets. Demonstrates REST API design, Pydantic models, and basic CRUD operations.

## Features
- Create new incidents
- List all incidents (filter by status)
- Get incident by ID
- Update incident status
- Automatic API docs at `/docs`

## Requirements
- Python 3.9+
- FastAPI + Uvicorn

## Setup & Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://localhost:8000/docs for interactive Swagger UI.

## Example Requests

Create incident:
```bash
curl -X POST http://localhost:8000/incidents \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Suspicious Login from New Country",
    "description": "User logged in from unusual location",
    "severity": "high",
    "reporter": "soc-analyst"
  }'
```

List incidents:
```bash
curl http://localhost:8000/incidents
```

## Future Improvements
- Add SQLite/PostgreSQL persistence
- Authentication (JWT)
- Severity validation
- Assignment and comments

## Author
Emmanuel Williams (@Jaymilkaze)
