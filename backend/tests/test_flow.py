import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from backend.app.main import app
from database import store
from agent.workflow import workflow


@pytest.fixture
def client(tmp_path, monkeypatch):
    engine = create_engine(f"sqlite:///{tmp_path}/test.db")
    monkeypatch.setattr(store, "engine", engine)
    with TestClient(app) as c:
        yield c
    engine.dispose()


def test_approval(client):
    key = "/api/cases/E001"
    result = client.post(key).json()
    assert result["progress"] == 100 and result["status"] == "Awaiting HR"
    assert client.post(key + "/approve").json()["status"] == "Day-one ready"
    assert client.post(key).json()["status"] == "Day-one ready"


def test_missing(client):
    assert client.post("/api/cases/unknown").status_code == 404


def test_no_policy():
    row = workflow.invoke({"employee": {"role_code": "unknown"}})
    assert row["tasks"] == [] and row["status"] == "Needs review"


def test_blocked(client):
    store.save_once("blocked", {"status": "Needs review"})
    assert client.post("/api/cases/blocked/approve").status_code == 409


def test_all_hires(client):
    hires = client.get("/api/employees").json()
    assert len(hires) == 30
    for hire in hires:
        case = client.post("/api/cases/" + hire["employee_id"]).json()
        assert len(case["tasks"]) == 5 and case["progress"] == 100
