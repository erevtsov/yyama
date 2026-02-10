"""Yyama - AI-powered project generator framework."""

from .templates.registry import get_registry, register_template, get_template
from .templates.web_app.template import WebAppTemplate

__version__ = "0.1.0"

__all__ = [
    "get_registry",
    "register_template",
    "get_template",
    "WebAppTemplate",
]


def hello() -> str:
    """Legacy hello function."""
    return "Hello from yyama!"
