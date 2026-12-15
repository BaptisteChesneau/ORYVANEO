"""API devis séjour (transport + activités + jours optimisés)."""

from __future__ import annotations

from fastapi import APIRouter, Query

from oryvaneo.domain import build_demo_quote

router = APIRouter(prefix="/api/v1", tags=["packages"])


@router.get("/packages/quote")
def quote_package(
    city: str = Query("lyon", description="Ville pilote"),
    days: int = Query(4, ge=1, le=7),
    interest: str = Query("culture"),
    from_code: str = Query("PAR", alias="from"),
) -> dict:
    """Devis démo façon agence — pas de réservation réelle."""
    quote = build_demo_quote(
        city=city,
        days=days,
        interest=interest,
        from_code=from_code,
    )
    return quote.summary_dict()
