def test_demo_users_create_get_delete(client) -> None:
    r = client.post("/demo/users/", json={"username": "sync", "age": 33})
    assert r.status_code == 201
    uid = r.json()["id"]
    g = client.get(f"/demo/users/{uid}")
    assert g.status_code == 200
    d = client.delete(f"/demo/users/{uid}")
    assert d.status_code == 204
    assert client.get(f"/demo/users/{uid}").status_code == 404
