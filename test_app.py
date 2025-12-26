import json
from app import app

def test_get_gists_for_octocat():
    client = app.test_client()

    response = client.get("/octocat")

    assert response.status_code == 200

    data = json.loads(response.data)

    assert isinstance(data, list)
    if len(data) > 0:
        assert "id" in data[0]
        assert "url" in data[0]
