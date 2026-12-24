"""Articles API, as a visitor uses it (API tests)
FR: API d'articles, comme un visiteur l'utilise (tests d'API)"""
import pytest
from app.api import create_app


@pytest.fixture
def client():
    return create_app().test_client()

def test_home_lists_the_endpoints(client):
    """The home address tells what the API offers
    FR: L'adresse d'accueil dit ce que propose l'API"""
    assert "/articles" in client.get("/").get_json()["endpoints"]

def test_list(client):
    """The list of articles can be read
    FR: La liste des articles se lit"""
    r = client.get("/articles")
    assert r.status_code == 200
    assert isinstance(r.get_json(), list)

def test_get_one(client):
    """One article can be read
    FR: Un article se lit"""
    assert client.get("/articles/1").get_json()["title"] == "Hello"

def test_get_missing_is_404(client):
    """An unknown article answers 404 (not found)
    FR: Un article inconnu répond 404 (introuvable)"""
    assert client.get("/articles/999").status_code == 404

def test_create(client):
    """A new article is saved and can be read back
    FR: Un nouvel article est enregistré et relisible"""
    r = client.post("/articles", json={"title": "Test", "content": "Body"})
    assert r.status_code == 201
    assert client.get(f"/articles/{r.get_json()['id']}").status_code == 200

def test_create_requires_title(client):
    """An article without a title is refused
    FR: Un article sans titre est refusé"""
    assert client.post("/articles", json={}).status_code == 400

def test_delete(client):
    """A deleted article is really gone
    FR: Un article supprimé a vraiment disparu"""
    assert client.delete("/articles/1").status_code == 204
    assert client.delete("/articles/1").status_code == 404
