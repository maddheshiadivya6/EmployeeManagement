import pytest
from fastapi.testclient import TestClient

from app.main import app

EMP = {"eid": 9001, "name": "Ravi Kumar", "age": 30, "salary": 50000, "design": "Developer"}


@pytest.fixture()
def client():
    with TestClient(app) as c:
        c.delete("/employees/9001")
        yield c
        c.delete("/employees/9001")


def test_crud_flow(client):
    r = client.post("/employees", json=EMP)
    assert r.status_code == 201 and r.json()["name"] == "Ravi Kumar"

    assert client.post("/employees", json=EMP).status_code == 409
    assert client.get("/employees/9001").json()["salary"] == 50000
    assert any(e["eid"] == 9001 for e in client.get("/employees").json())

    r = client.put("/employees/9001", json={"salary": 65000, "design": "Senior Developer"})
    assert r.status_code == 200 and r.json()["salary"] == 65000 and r.json()["age"] == 30

    assert client.delete("/employees/9001").status_code == 200
    r = client.get("/employees/9001")
    assert r.status_code == 404 and r.json()["error"] == "EmployeeNotFoundException"


@pytest.mark.parametrize(
    "override",
    [{"age": 10}, {"salary": -5}, {"name": "  "}, {"name": "R2D2"}, {"eid": 0}, {"design": ""}],
)
def test_validation_errors(client, override):
    r = client.post("/employees", json={**EMP, **override})
    assert r.status_code == 422 and r.json()["error"] == "ValidationError"


def test_update_requires_a_field(client):
    client.post("/employees", json=EMP)
    assert client.put("/employees/9001", json={}).status_code == 422


def test_update_and_delete_missing(client):
    assert client.put("/employees/9001", json={"age": 40}).status_code == 404
    assert client.delete("/employees/9001").status_code == 404
