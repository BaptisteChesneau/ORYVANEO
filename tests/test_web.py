"""Smoke tests du front démo FastAPI + devis paquet."""

from fastapi.testclient import TestClient

from oryvaneo.app import create_app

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
    assert "depart_date" in response.text
    assert "69001" in response.text
    assert "S'inscrire" not in response.text
    assert 'id="site-header"' in response.text
    assert 'id="site-footer"' in response.text
    assert "/static/js/shared/layout.js" in response.text
    assert "/static/css/index.css" in response.text
    assert "/comment-ca-marche" in response.text
    assert "/exemples" in response.text


def test_content_pages() -> None:
    comment = client.get("/comment-ca-marche")
    assert comment.status_code == 200
    assert "Trois étapes pour un séjour cadré" in comment.text
    assert "/static/css/comment-ca-marche.css" in comment.text
    assert "/static/js/comment-ca-marche.js" in comment.text

    exemples = client.get("/exemples")
    assert exemples.status_code == 200
    assert "Aperçus réalistes" in exemples.text
    assert "/static/css/exemples.css" in exemples.text


def test_legal_pages() -> None:
    for name in ("mentions-legales", "rgpd", "cookies"):
        response = client.get(f"/{name}")
        assert response.status_code == 200
        assert "ORYVANEO" in response.text
        assert f"/static/css/{name}.css" in response.text
        assert f"/static/js/{name}.js" in response.text
        assert "/static/js/shared/layout.js" in response.text


def test_partials_html() -> None:
    header = client.get("/partials/header.html")
    assert header.status_code == 200
    assert "/comment-ca-marche" in header.text
    assert "/exemples" in header.text
    assert 'href="/"' in header.text

    footer = client.get("/partials/footer.html")
    assert footer.status_code == 200
    assert "/mentions-legales" in footer.text
    assert "/rgpd" in footer.text
    assert "/cookies" in footer.text
    assert 'href="/"' in footer.text


def test_results_page() -> None:
    response = client.get(
        "/results?city=lyon&interest=culture&from=PAR"
        "&depart_at=2026-12-29T08:30&return_at=2027-01-01T18:30"
    )
    assert response.status_code == 200
    assert "Devis" in response.text or "devis" in response.text
    assert "/static/css/results.css" in response.text
    assert "/static/js/results.js" in response.text
    assert "/static/js/models/api.js" in response.text


def test_detail_page() -> None:
    response = client.get(
        "/detail?city=lyon&day=1&interest=culture&from=PAR"
        "&depart_at=2026-12-29T08:30&return_at=2027-01-01T18:30"
    )
    assert response.status_code == 200
    assert "Récap du jour" in response.text
    assert "aucune réservation ni paiement" in response.text.lower()
    assert "/static/css/detail.css" in response.text
    assert "/static/js/detail.js" in response.text


def test_quote_api_with_schedule() -> None:
    response = client.get(
        "/api/v1/packages/quote",
        params={
            "city": "lyon",
            "interest": "culture",
            "from": "PAR",
            "depart_at": "2026-12-29T08:30",
            "return_at": "2027-01-01T18:30",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["city_postal"] == "69001"
    assert body["from_postal"] == "75001"
    assert body["days"] == 4
    assert body["schedule"]["depart_at"].startswith("2026-12-29")
    assert body["costs"]["transport_eur"] > 0
    assert body["booking_enabled"] is False


def test_static_assets() -> None:
    brand = client.get("/static/css/brand.css")
    assert brand.status_code == 200
    assert "--ocean" in brand.text

    fonts = client.get("/static/libs/fonts.css")
    assert fonts.status_code == 200
    assert "fonts.googleapis.com" in fonts.text

    layout = client.get("/static/js/shared/layout.js")
    assert layout.status_code == 200
    assert "/partials/header.html" in layout.text

    api = client.get("/static/js/models/api.js")
    assert api.status_code == 200
    assert "fetchQuote" in api.text

    logo = client.get("/static/assets/logo.png")
    assert logo.status_code == 200
    assert logo.headers["content-type"].startswith("image/")
