"""Front démo ORYVANEO — FastAPI + static + API devis (sans auth ni paiement)."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from oryvaneo.api.routes_packages import router as packages_router

STATIC_DIR = Path(__file__).resolve().parent / "static"


def create_app() -> FastAPI:
    app = FastAPI(
        title="ORYVANEO",
        description=(
            "Démo Itinéraire de vacances — transport + activités + jours optimisés. "
            "Prototype formation, sans auth ni paiement."
        ),
        version="0.2.0",
    )

    app.include_router(packages_router)
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    @app.get("/")
    def home() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/results")
    def results() -> FileResponse:
        return FileResponse(STATIC_DIR / "results.html")

    @app.get("/detail")
    def detail() -> FileResponse:
        return FileResponse(STATIC_DIR / "detail.html")

    @app.get("/mentions-legales")
    def mentions_legales() -> FileResponse:
        return FileResponse(STATIC_DIR / "mentions-legales.html")

    @app.get("/rgpd")
    def rgpd() -> FileResponse:
        return FileResponse(STATIC_DIR / "rgpd.html")

    @app.get("/cookies")
    def cookies() -> FileResponse:
        return FileResponse(STATIC_DIR / "cookies.html")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "oryvaneo-web"}

    return app


app = create_app()


def main() -> None:
    """Point d'entrée CLI : `oryvaneo-web` ou `python -m oryvaneo.web.app`."""
    import uvicorn

    uvicorn.run("oryvaneo.web.app:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
