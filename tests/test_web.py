"""Smoke tests du front démo FastAPI + devis paquet."""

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
    assert "Composer mon séjour" in response.text
    assert "S'inscrire" not in response.text
    assert "pas de compte ni paiement" in response.text


def test_results_page() -> None:
    response = client.get("/results?city=lyon&days=4&interest=culture&from=PAR")
    assert response.status_code == 200
    assert "Devis" in response.text or "devis" in response.text


def test_detail_page() -> None:
    response = client.get("/detail?city=lyon&day=1&days=4&interest=culture&from=PAR")
    assert response.status_code == 200
    assert "Récap du jour" in response.text
    assert "aucune réservation ni paiement" in response.text.lower()


def test_quote_api() -> None:
    response = client.get(
        "/api/v1/packages/quote",
        params={"city": "lyon", "days": 4, "interest": "culture", "from": "PAR"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["costs"]["transport_eur"] > 0
    assert body["costs"]["activities_eur"] >= 0
    assert body["costs"]["total_eur"] == body["costs"]["transport_eur"] + body["costs"][
        "activities_eur"
    ]
    assert body["booking_enabled"] is False
    assert body["optimization"]["walk_km_saved_vs_naive"] > 0
    assert len(body["day_plans"]) == 4


def test_static_assets() -> None:
    css = client.get("/static/css/styles.css")
    assert css.status_code == 200
    assert "--ocean" in css.text

    js = client.get("/static/js/data.js")
    assert js.status_code == 200
    assert "fetchQuote" in js.text

    logo = client.get("/static/assets/logo.png")
    assert logo.status_code == 200
    assert logo.headers["content-type"].startswith("image/")
