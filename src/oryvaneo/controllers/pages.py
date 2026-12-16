"""Contrôleur pages - sert les vues HTML (MVC View)."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

VIEWS_DIR = Path(__file__).resolve().parent.parent / "views"
PAGES_DIR = VIEWS_DIR / "pages"
PARTIALS_DIR = VIEWS_DIR / "partials"

_PAGE_ROUTES = {
    "/": "index.html",
    "/results": "results.html",
    "/detail": "detail.html",
    "/comment-ca-marche": "comment-ca-marche.html",
    "/exemples": "exemples.html",
    "/mentions-legales": "mentions-legales.html",
    "/rgpd": "rgpd.html",
    "/cookies": "cookies.html",
}


def register_page_routes(app: FastAPI) -> None:
    """Enregistre les routes qui renvoient les fichiers de vue HTML."""

    for route, filename in _PAGE_ROUTES.items():
        app.add_api_route(
            route,
            _make_page_handler(filename),
            methods=["GET"],
            include_in_schema=False,
        )

    @app.get("/partials/{name}", include_in_schema=False)
    def partial(name: str) -> FileResponse:
        safe = Path(name).name
        path = PARTIALS_DIR / safe
        if not path.is_file():
            raise HTTPException(status_code=404, detail="Partial introuvable")
        return FileResponse(path)


def _make_page_handler(filename: str):
    def handler() -> FileResponse:
        return FileResponse(PAGES_DIR / filename)

    handler.__name__ = f"page_{filename.replace('.', '_').replace('-', '_')}"
    return handler
