"""Compat - préférer ``oryvaneo.models`` (MVC)."""

from oryvaneo.models import (
    Activity,
    DayPlan,
    PackageQuote,
    TransportLeg,
    build_demo_quote,
)

__all__ = [
    "Activity",
    "DayPlan",
    "PackageQuote",
    "TransportLeg",
    "build_demo_quote",
]
