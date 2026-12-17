
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200

def test_employees():
    client = app.test_client()
    response = client.get("/employees")
    assert response.status_code == 200

def test_add_employee():
    client = app.test_client()

    response = client.post(
        "/employees",
        json={"name": "Dhanunjay", "role": "DevOps Engineer"}
    )

    assert response.status_code == 201
    assert response.json["name"] == "Dhanunjay"

def test_invalid_employee():
    client = app.test_client()

    response = client.post(
        "/employees",
        json={"name": "Dhanunjay"}
    )

    assert response.status_code == 400
