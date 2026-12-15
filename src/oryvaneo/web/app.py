"""Front démo ORYVANEO — FastAPI + fichiers statiques (données fictives)."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

STATIC_DIR = Path(__file__).resolve().parent / "static"


def create_app() -> FastAPI:
    app = FastAPI(
        title="ORYVANEO",
        description="Front démo budget-first — prototype formation, sans auth ni paiement.",
        version="0.1.0",
    )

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
