"""Smoke tests du front démo FastAPI."""

from fastapi.testclient import TestClient

from oryvaneo.web import create_app

client = TestClient(create_app())


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_home_page() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "ORYVANEO" in response.text
    assert "itineraire" in response.text.lower() or "itinéraire" in response.text.lower()
    assert "S'inscrire" not in response.text
    assert "pas de compte ni paiement" in response.text
    assert "Créer mon itinéraire" in response.text


def test_results_page() -> None:
    response = client.get("/results?city=lyon&days=4&interest=culture")
    assert response.status_code == 200
    assert "Itinéraire" in response.text


def test_detail_page() -> None:
    response = client.get("/detail?city=lyon&day=1&days=4&interest=culture")
    assert response.status_code == 200
    assert "Récap du jour" in response.text
    assert "aucune réservation ni paiement" in response.text.lower()


def test_static_assets() -> None:
    css = client.get("/static/css/styles.css")
    assert css.status_code == 200
    assert "--ocean" in css.text

    js = client.get("/static/js/data.js")
    assert js.status_code == 200
    assert "itineraries" in js.text

    logo = client.get("/static/assets/logo.png")
    assert logo.status_code == 200
    assert logo.headers["content-type"].startswith("image/")
