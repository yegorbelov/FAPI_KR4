import pytest
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.inmemory_users import get_user_store
from main import app

fake = Faker()


@pytest.fixture
async def async_client() -> AsyncClient:
    store: dict[int, dict] = {}
    app.dependency_overrides[get_user_store] = lambda: store
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_create_user_201(async_client: AsyncClient) -> None:
    username = fake.user_name()
    age = fake.random_int(min=19, max=90)
    r = await async_client.post("/demo/users/", json={"username": username, "age": age})
    assert r.status_code == 201
    data = r.json()
    assert data["id"] == 1
    assert data["username"] == username
    assert data["age"] == age


@pytest.mark.asyncio
async def test_get_user_200(async_client: AsyncClient) -> None:
    username = fake.user_name()
    age = 30
    created = await async_client.post("/demo/users/", json={"username": username, "age": age})
    uid = created.json()["id"]
    r = await async_client.get(f"/demo/users/{uid}")
    assert r.status_code == 200
    assert r.json()["username"] == username


@pytest.mark.asyncio
async def test_get_user_404(async_client: AsyncClient) -> None:
    r = await async_client.get("/demo/users/999")
    assert r.status_code == 404


@pytest.mark.asyncio
async def test_delete_user_204(async_client: AsyncClient) -> None:
    created = await async_client.post("/demo/users/", json={"username": "x", "age": 20})
    uid = created.json()["id"]
    r = await async_client.delete(f"/demo/users/{uid}")
    assert r.status_code == 204


@pytest.mark.asyncio
async def test_delete_user_twice_404(async_client: AsyncClient) -> None:
    created = await async_client.post("/demo/users/", json={"username": "y", "age": 21})
    uid = created.json()["id"]
    assert (await async_client.delete(f"/demo/users/{uid}")).status_code == 204
    r2 = await async_client.delete(f"/demo/users/{uid}")
    assert r2.status_code == 404
