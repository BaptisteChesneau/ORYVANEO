"""Contrôleurs (MVC) - routes pages HTML et API."""

from oryvaneo.controllers.packages import router as packages_router
from oryvaneo.controllers.pages import register_page_routes

__all__ = ["packages_router", "register_page_routes"]
