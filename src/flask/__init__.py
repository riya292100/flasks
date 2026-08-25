"""A simple framework for building complex web applications."""

from __future__ import annotations

__version__ = "3.1.3"

from flask import json as json
from flask.app import Flask as Flask
from flask.blueprints import Blueprint as Blueprint
from flask.config import Config as Config
from flask.ctx import after_this_request as after_this_request
from flask.ctx import copy_current_request_context as copy_current_request_context
from flask.ctx import has_app_context as has_app_context
from flask.ctx import has_request_context as has_request_context
from flask.globals import current_app as current_app
from flask.globals import g as g
from flask.globals import request as request
from flask.globals import session as session
from flask.helpers import abort as abort
from flask.helpers import flash as flash
from flask.helpers import get_flashed_messages as get_flashed_messages
from flask.helpers import get_template_attribute as get_template_attribute
from flask.helpers import make_response as make_response
from flask.helpers import redirect as redirect
from flask.helpers import send_file as send_file
from flask.helpers import send_from_directory as send_from_directory
from flask.helpers import stream_with_context as stream_with_context
from flask.helpers import url_for as url_for
from flask.json import jsonify as jsonify
from flask.templating import render_template as render_template
from flask.templating import render_template_string as render_template_string
from flask.wrappers import Request as Request
from flask.wrappers import Response as Response

__all__ = [
    "Flask",
    "Request",
    "Response",
    "Blueprint",
    "Config",
    "request",
    "session",
    "current_app",
    "g",
    "abort",
    "make_response",
    "redirect",
    "render_template",
    "render_template_string",
    "jsonify",
    "send_file",
    "send_from_directory",
    "flash",
    "get_flashed_messages",
    "url_for",
    "has_app_context",
    "has_request_context",
    "after_this_request",
    "copy_current_request_context",
    "stream_with_context",
    "json",
    "__version__",
]
