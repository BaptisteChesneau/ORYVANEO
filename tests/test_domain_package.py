"""Tests du modèle devis agence + optimisation."""

from oryvaneo.domain import build_demo_quote


def test_build_demo_quote_totals() -> None:
    quote = build_demo_quote(
        city="lyon",
        interest="culture",
        from_code="PAR",
        depart_at="2026-12-29T08:30",
        return_at="2027-01-01T18:30",
    )
    assert quote.transport.price_eur == 78.0
    assert quote.city_postal == "69001"
    assert quote.from_postal == "75001"
    assert quote.activities_total_eur > 0
    assert quote.package_total_eur == quote.transport.price_eur + quote.activities_total_eur
    assert quote.booking_enabled is False
    assert quote.walk_km_saved_vs_naive > 0
    assert len(quote.day_plans) == 4


def test_summary_dict_shape() -> None:
    data = build_demo_quote(
        city="nantes",
        depart_at="2026-12-20T09:00",
        return_at="2026-12-22T19:00",
    ).summary_dict()
    assert "costs" in data and "optimization" in data and "schedule" in data
    assert data["datatourisme_cited"] is True
    assert data["days"] == 3
    assert all("activities_total_eur" in d for d in data["day_plans"])
