"""Internal helper functions for Flask application setup, CLI wiring, and config loading."""

from __future__ import annotations

import os
import sys
import typing as t
from datetime import timedelta

if t.TYPE_CHECKING:
    from .app import Flask
    from .sansio.scaffold import Scaffold


def setup_cli_group(app: Flask) -> None:
    """Wire up the Click CLI group and commands onto the Flask app."""
    from .cli import AppGroup

    app.cli = AppGroup()


def parse_session_lifetime(value: int | float | timedelta) -> timedelta:
    """Parse session lifetime configuration into a standard timedelta."""
    if isinstance(value, timedelta):
        return value
    return timedelta(seconds=value)


def resolve_root_path(import_name: str) -> str:
    """Infer the root path for a given import name."""
    module = sys.modules.get(import_name)
    if module is not None and hasattr(module, "__file__") and module.__file__ is not None:
        return os.path.dirname(os.path.abspath(module.__file__))

    # Fallback to current working directory if import name cannot be resolved
    return os.getcwd()


def load_config_defaults(app: Flask) -> None:
    """Load core default configuration variables into the app config."""
    app.config.setdefault("ENV", "production")
    app.config.setdefault("DEBUG", False)
    app.config.setdefault("TESTING", False)
    app.config.setdefault("PROPAGATE_EXCEPTIONS", None)
    app.config.setdefault("SECRET_KEY", None)
    app.config.setdefault("PERMANENT_SESSION_LIFETIME", timedelta(days=31))
    app.config.setdefault("USE_X_SENDFILE", False)
    app.config.setdefault("SERVER_NAME", None)
    app.config.setdefault("APPLICATION_ROOT", "/")
    app.config.setdefault("SESSION_COOKIE_NAME", "session")
    app.config.setdefault("SESSION_COOKIE_DOMAIN", None)
    app.config.setdefault("SESSION_COOKIE_PATH", None)
    app.config.setdefault("SESSION_COOKIE_HTTPONLY", True)
    app.config.setdefault("SESSION_COOKIE_SECURE", False)
    app.config.setdefault("SESSION_COOKIE_SAMESITE", "Lax")
    app.config.setdefault("SESSION_REFRESH_EACH_REQUEST", True)
    app.config.setdefault("MAX_CONTENT_LENGTH", None)
    app.config.setdefault("SEND_FILE_MAX_AGE_DEFAULT", None)
    app.config.setdefault("TRAP_BAD_REQUEST_ERRORS", None)
    app.config.setdefault("TRAP_HTTP_EXCEPTIONS", False)
    app.config.setdefault("EXPLAIN_TEMPLATE_LOADING", False)
    app.config.setdefault("PREFERRED_URL_SCHEME", "http")
    app.config.setdefault("TEMPLATES_AUTO_RELOAD", None)
    app.config.setdefault("MAX_COOKIE_SIZE", 4093)
