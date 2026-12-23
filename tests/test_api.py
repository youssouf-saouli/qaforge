"""Functional API tests (equivalent of the Postman collection) using Flask's test client."""
import pytest
from app.api import create_app


@pytest.fixture
def client():
    return create_app().test_client()

def test_home_lists_the_endpoints(client):
    assert "/articles" in client.get("/").get_json()["endpoints"]

def test_list(client):
    r = client.get("/articles")
    assert r.status_code == 200 and isinstance(r.get_json(), list)

def test_get_one(client):
    assert client.get("/articles/1").get_json()["title"] == "Hello"

def test_get_missing_is_404(client):
    assert client.get("/articles/999").status_code == 404

def test_create(client):
    r = client.post("/articles", json={"title": "Test", "content": "Body"})
    assert r.status_code == 201
    assert client.get(f"/articles/{r.get_json()['id']}").status_code == 200

def test_create_requires_title(client):
    assert client.post("/articles", json={}).status_code == 400

def test_delete(client):
    assert client.delete("/articles/1").status_code == 204
    assert client.delete("/articles/1").status_code == 404
