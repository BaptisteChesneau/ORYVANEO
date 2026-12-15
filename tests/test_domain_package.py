"""Tests du modèle devis agence + optimisation."""

from oryvaneo.domain import build_demo_quote


def test_build_demo_quote_totals() -> None:
    quote = build_demo_quote(city="lyon", days=4, interest="culture", from_code="PAR")
    assert quote.transport.price_eur == 78.0
    assert quote.activities_total_eur > 0
    assert quote.package_total_eur == quote.transport.price_eur + quote.activities_total_eur
    assert quote.booking_enabled is False
    assert quote.walk_km_saved_vs_naive > 0
    assert len(quote.day_plans) == 4


def test_summary_dict_shape() -> None:
    data = build_demo_quote(city="nantes", days=3).summary_dict()
    assert "costs" in data and "optimization" in data
    assert data["datatourisme_cited"] is True
    assert all("activities_total_eur" in d for d in data["day_plans"])
