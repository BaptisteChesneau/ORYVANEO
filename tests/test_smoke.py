"""Smoke tests - le package s'importe et expose une version."""

from oryvaneo import __version__


def test_package_version() -> None:
    assert __version__
    assert isinstance(__version__, str)
