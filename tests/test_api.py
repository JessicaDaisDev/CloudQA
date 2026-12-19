from fastapi.testclient import TestClient
from api import app
import pytest


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}



def test_api_crud_lifecycle(test_table):
    payload = {
        "title": "Automated API test",
        "description": "Testing the complete defect lifecycle.",
        "severity": "High"
    }

    # Create
    response = client.post("/defects", json=payload)
    assert response.status_code == 201

    defect = response.json()
    defect_id = defect["defect_id"]

    assert defect["title"] == payload["title"]
    assert defect["status"] == "Open"

    # Retrieve
    response = client.get(f"/defects/{defect_id}")
    assert response.status_code == 200
    assert response.json() == defect

    # List
    response = client.get("/defects")
    assert response.status_code == 200
    assert response.json() == [defect]

    # Update
    response = client.patch(
        f"/defects/{defect_id}",
        json={"status": "In Progress"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "In Progress"

    # Delete
    response = client.delete(f"/defects/{defect_id}")
    assert response.status_code == 204

    # Verify deletion
    response = client.get(f"/defects/{defect_id}")
    assert response.status_code == 404



@pytest.mark.parametrize("payload", [
    {
        "title": "Invalid severity",
        "description": "Testing validation",
        "severity": "Banana"
    },
    {
        "description": "Missing title",
        "severity": "High"
    },
    {
        "title": "",
        "description": "Empty title",
        "severity": "High"
    },
    {
        "title": "Missing description",
        "severity": "High"
    }
])
def test_invalid_create_request(test_table, payload):
    response = client.post("/defects", json=payload)

    assert response.status_code == 422
    assert client.get("/defects").json() == []


def test_missing_defect_requests(test_table):
    path = "/defects/nonexistent-defect-id"

    assert client.get(path).status_code == 404
    assert client.patch(
        path, json={"status": "Resolved"}
    ).status_code == 404
    assert client.delete(path).status_code == 404

    assert client.get("/defects").json() == []


def test_invalid_patch_status(test_table):
    response = client.post("/defects", json={
        "title": "Status validation test",
        "description": "Testing invalid status.",
        "severity": "High"
    })

    assert response.status_code == 201

    original = response.json()
    path = f"/defects/{original['defect_id']}"

    response = client.patch(path, json={"status": "Banana"})

    assert response.status_code == 422
    assert client.get(path).json() == original
    