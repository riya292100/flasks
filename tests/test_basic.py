"""Core Flask application initialization and configuration tests."""

from flask import Flask


def test_app_init() -> None:
    app = Flask("test_app")
    assert app.import_name == "test_app"
    assert app.name == "test_app"
    assert not app.debug
    assert not app.testing


def test_app_config_override() -> None:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "custom_secret_key"
    app.config["TESTING"] = True

    assert app.config["SECRET_KEY"] == "custom_secret_key"
    assert app.config["TESTING"] is True


def test_app_context() -> None:
    app = Flask(__name__)
    with app.app_context():
        from flask import current_app

        assert current_app.name == app.name
