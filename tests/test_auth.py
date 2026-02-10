def test_login_success(client):
    payload = {"email": "eve.holt@reqres.in", "password": "pistol"}
    r = client.post("/api/login", json=payload)
    assert r.status_code == 200
    assert "token" in r.json()


def test_login_missing_password(client):
    payload = {"email": "eve.holt@reqres.in"}
    r = client.post("/api/login", json=payload)
    assert r.status_code == 400
    assert "error" in r.json()
