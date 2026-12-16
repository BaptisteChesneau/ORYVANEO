"""Front démo ORYVANEO - FastAPI + static + API devis (sans auth ni paiement)."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from oryvaneo.api.routes_packages import router as packages_router

STATIC_DIR = Path(__file__).resolve().parent / "static"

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


def create_app() -> FastAPI:
    app = FastAPI(
        title="ORYVANEO",
        description=(
            "Démo Itinéraire de vacances - transport + activités + jours optimisés. "
            "Prototype formation, sans auth ni paiement."
        ),
        version="0.2.0",
    )

    app.include_router(packages_router)
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    for route, filename in _PAGE_ROUTES.items():
        app.add_api_route(
            route,
            _make_page_handler(filename),
            methods=["GET"],
            include_in_schema=False,
        )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "oryvaneo-web"}

    return app


def _make_page_handler(filename: str):
    def handler() -> FileResponse:
        return FileResponse(STATIC_DIR / filename)

    handler.__name__ = f"page_{filename.replace('.', '_').replace('-', '_')}"
    return handler


app = create_app()


def main() -> None:
    """Point d'entrée CLI : `oryvaneo-web` ou `python -m oryvaneo.web.app`."""
    import uvicorn

    uvicorn.run("oryvaneo.web.app:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
