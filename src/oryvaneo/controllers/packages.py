"""Contrôleur API - devis séjour (transport + activités + jours optimisés)."""

from __future__ import annotations

from fastapi import APIRouter, Query

from oryvaneo.models import build_demo_quote

router = APIRouter(prefix="/api/v1", tags=["packages"])


@router.get("/packages/quote")
def quote_package(
    city: str = Query("lyon", description="Ville pilote"),
    days: int | None = Query(None, ge=1, le=7),
    interest: str = Query("culture"),
    from_code: str = Query("PAR", alias="from"),
    depart_at: str | None = Query(None, description="ISO départ (date+heure)"),
    return_at: str | None = Query(None, description="ISO retour (date+heure)"),
) -> dict:
    """Devis démo façon agence - pas de réservation réelle."""
    quote = build_demo_quote(
        city=city,
        days=days,
        interest=interest,
        from_code=from_code,
        depart_at=depart_at,
        return_at=return_at,
    )
    return quote.summary_dict()
