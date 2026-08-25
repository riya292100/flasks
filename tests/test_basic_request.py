"""Tests covering Flask Request context, parameters, headers, and form parsing."""

import pytest
from flask import Flask, request


def test_request_args() -> None:
    app = Flask(__name__)

    @app.route("/args")
    def show_args():
        return f"{request.args.get('name')}:{request.args.get('age')}"

    client = app.test_client()
    res = client.get("/args?name=Alice&age=30")
    assert res.data == b"Alice:30"


def test_request_headers() -> None:
    app = Flask(__name__)

    @app.route("/headers")
    def show_header():
        return request.headers.get("X-Custom-Header", "missing")

    client = app.test_client()
    res = client.get("/headers", headers={"X-Custom-Header": "FlaskTest"})
    assert res.data == b"FlaskTest"


def test_request_form_data() -> None:
    app = Flask(__name__)

    @app.route("/form", methods=["POST"])
    def post_form():
        return f"{request.form.get('username')}"

    client = app.test_client()
    res = client.post("/form", data={"username": "flask_user"})
    assert res.data == b"flask_user"


def test_request_json() -> None:
    app = Flask(__name__)

    @app.route("/json", methods=["POST"])
    def post_json():
        data = request.get_json()
        return {"received": data["key"]}

    client = app.test_client()
    res = client.post("/json", json={"key": "value"})
    assert res.status_code == 200
    assert res.json == {"received": "value"}


def test_request_context_outside_view() -> None:
    app = Flask(__name__)
    with pytest.raises(RuntimeError):
        _ = request.args
