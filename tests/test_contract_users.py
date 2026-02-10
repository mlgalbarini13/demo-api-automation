def test_users_list_contract(client):
    r = client.get("/api/users", params={"page": 2})
    assert r.status_code == 200

    body = r.json()

    # Top-level contract
    for key in ("page", "per_page", "total", "total_pages", "data", "support"):
        assert key in body

    assert isinstance(body["page"], int)
    assert isinstance(body["per_page"], int)
    assert isinstance(body["total"], int)
    assert isinstance(body["total_pages"], int)
    assert isinstance(body["data"], list)
    assert len(body["data"]) > 0

    # User item contract
    user = body["data"][0]
    for key in ("id", "email", "first_name", "last_name", "avatar"):
        assert key in user

    assert isinstance(user["id"], int)
    assert isinstance(user["email"], str)
    assert isinstance(user["first_name"], str)
    assert isinstance(user["last_name"], str)
    assert isinstance(user["avatar"], str)
