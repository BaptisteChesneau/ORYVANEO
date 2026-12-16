"""Application ORYVANEO - assemblage MVC (modèles, vues, contrôleurs)."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from oryvaneo.controllers import packages_router, register_page_routes
from oryvaneo.views import STATIC_DIR


def create_app() -> FastAPI:
    app = FastAPI(
        title="ORYVANEO",
        description=(
            "Démo Itinéraire de vacances - transport + activités + jours optimisés. "
            "Architecture MVC : models / views / controllers."
        ),
        version="0.3.0",
    )

    # Contrôleur API
    app.include_router(packages_router)

    # Vues statiques (CSS, JS, libs, assets)
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

    # Contrôleur pages HTML + partials
    register_page_routes(app)

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "oryvaneo-web", "architecture": "mvc"}

    return app


app = create_app()


def main() -> None:
    """Point d'entrée CLI : `oryvaneo-web` ou `python -m oryvaneo.app`."""
    import uvicorn

    uvicorn.run("oryvaneo.app:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
