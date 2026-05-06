import pytest
from fastapi.testclient import TestClient

from app.inmemory_users import get_user_store
from main import app


@pytest.fixture
def client() -> TestClient:
    store: dict[int, dict] = {}
    app.dependency_overrides[get_user_store] = lambda: store
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
