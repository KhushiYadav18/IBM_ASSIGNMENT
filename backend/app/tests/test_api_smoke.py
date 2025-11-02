from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_root_auth_flow():
    # signup
    r = client.post("/api/auth/signup", json={"email": "a@example.com", "password": "pass"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create course
    r = client.post("/api/courses/", json={"name": "Math"}, headers=headers)
    assert r.status_code == 200
    course_id = r.json()["id"]

    # create assignment
    from datetime import datetime, timedelta
    due = (datetime.utcnow() + timedelta(days=5)).isoformat()
    r = client.post(
        "/api/assignments/",
        json={"course_id": course_id, "title": "HW1", "due_date": due, "estimated_hours": 5, "weight": 20},
        headers=headers,
    )
    assert r.status_code == 200
    assignment_id = r.json()["id"]

    # plan
    r = client.post("/api/planner/plan", json={"assignment_id": assignment_id}, headers=headers)
    assert r.status_code == 200
    data = r.json()
    assert "priority_score" in data and "sessions" in data


