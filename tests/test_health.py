def test_reqres_api_is_up(client):
    r = client.get("/api/users", params={"page": 2})
    assert r.status_code == 200

    body = r.json()
    assert "data" in body
    assert isinstance(body["data"], list)
    assert len(body["data"]) > 0
