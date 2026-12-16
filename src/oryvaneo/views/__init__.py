"""Vues (MVC) - pages HTML, partials, CSS, JS, assets."""

from pathlib import Path

VIEWS_DIR = Path(__file__).resolve().parent
PAGES_DIR = VIEWS_DIR / "pages"
PARTIALS_DIR = VIEWS_DIR / "partials"
STATIC_DIR = VIEWS_DIR / "static"

__all__ = ["VIEWS_DIR", "PAGES_DIR", "PARTIALS_DIR", "STATIC_DIR"]
