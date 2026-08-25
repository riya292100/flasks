"""Tests covering Flask Response generation, status codes, cookies, and return types."""

from flask import Flask, Response, make_response


def test_string_response() -> None:
    app = Flask(__name__)

    @app.route("/")
    def index():
        return "Hello World", 200, {"X-Framework": "Flask"}

    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.data == b"Hello World"
    assert res.headers["X-Framework"] == "Flask"


def test_dict_json_response() -> None:
    app = Flask(__name__)

    @app.route("/api/user")
    def api_user():
        return {"id": 1, "active": True}

    client = app.test_client()
    res = client.get("/api/user")
    assert res.status_code == 200
    assert res.content_type == "application/json"
    assert res.json == {"id": 1, "active": True}


def test_make_response_cookies() -> None:
    app = Flask(__name__)

    @app.route("/cookie")
    def set_cookie():
        resp = make_response("Cookie set")
        resp.set_cookie("session_id", "xyz123", httponly=True, samesite="Lax")
        return resp

    client = app.test_client()
    res = client.get("/cookie")
    assert "session_id=xyz123" in res.headers.get("Set-Cookie", "")


def test_custom_response_class() -> None:
    class CustomResponse(Response):
        default_mimetype = "text/plain"

    app = Flask(__name__)
    app.response_class = CustomResponse

    @app.route("/custom")
    def custom():
        return "plain text"

    client = app.test_client()
    res = client.get("/custom")
    assert res.mimetype == "text/plain"
