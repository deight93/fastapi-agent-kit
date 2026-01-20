
def test_get_healthcheck_ok(client):
    response = client.get("/healthcheck/")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
