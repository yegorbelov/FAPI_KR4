from fastapi.testclient import TestClient

from main import app


def test_root() -> None:
    with TestClient(app) as client:
        r = client.get("/")
    assert r.status_code == 200
    assert "message" in r.json()


def test_custom_exception_a() -> None:
    with TestClient(app) as client:
        r = client.get("/examples/rule", params={"ready": False})
    assert r.status_code == 400
    data = r.json()
    assert data["code"] == "rule_violation"
    assert "Not ready" in data["message"]


def test_custom_exception_a_ok() -> None:
    with TestClient(app) as client:
        r = client.get("/examples/rule", params={"ready": True})
    assert r.status_code == 200


def test_custom_exception_b() -> None:
    with TestClient(app) as client:
        r = client.get("/examples/resource/1")
    assert r.status_code == 404
    data = r.json()
    assert data["code"] == "resource_missing"


def test_custom_exception_b_ok() -> None:
    with TestClient(app) as client:
        r = client.get("/examples/resource/42")
    assert r.status_code == 200
    assert r.json()["item_id"] == 42


def test_register_valid() -> None:
    with TestClient(app) as client:
        r = client.post(
            "/register",
            json={
                "username": "alice",
                "age": 25,
                "email": "alice@example.com",
                "password": "secret123",
            },
        )
    assert r.status_code == 200
    body = r.json()
    assert body["username"] == "alice"
    assert body["phone"] == "Unknown"


def test_register_validation_error_shape() -> None:
    with TestClient(app) as client:
        r = client.post(
            "/register",
            json={
                "username": "bob",
                "age": 10,
                "email": "not-an-email",
                "password": "short",
            },
        )
    assert r.status_code == 422
    data = r.json()
    assert data["code"] == "validation_error"
    assert "errors" in data
    assert len(data["errors"]) >= 1
