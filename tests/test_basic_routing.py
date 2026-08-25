"""Tests covering Flask routing, URL converters, blueprint registration, and error handlers."""

from flask import Blueprint, Flask, abort


def test_url_converter() -> None:
    app = Flask(__name__)

    @app.route("/user/<int:user_id>")
    def user_detail(user_id: int):
        return f"User ID: {user_id}"

    client = app.test_client()
    res = client.get("/user/42")
    assert res.data == b"User ID: 42"

    res_invalid = client.get("/user/abc")
    assert res_invalid.status_code == 404


def test_blueprint_routing() -> None:
    app = Flask(__name__)
    bp = Blueprint("auth", __name__, url_prefix="/auth")

    @bp.route("/login")
    def login():
        return "Login Page"

    app.register_blueprint(bp)

    client = app.test_client()
    res = client.get("/auth/login")
    assert res.data == b"Login Page"


def test_custom_error_handler() -> None:
    app = Flask(__name__)

    @app.errorhandler(404)
    def not_found(e):
        return "Custom 404", 404

    @app.route("/trigger-404")
    def trigger():
        abort(404)

    client = app.test_client()
    res = client.get("/trigger-404")
    assert res.status_code == 404
    assert res.data == b"Custom 404"
