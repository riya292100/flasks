# Flask

Flask is a lightweight WSGI web application framework designed to make getting started quick and easy, with the ability to scale up to complex applications.

---

## Architecture & Layering

Flask is designed around a modular, layered architecture that separates WSGI routing, context dispatching, and application scaffolding:

```
+-------------------------------------------------------------+
|                         Flask App                           |
|                    (src/flask/app.py)                       |
+-------------------------------------------------------------+
                              |
       +----------------------+----------------------+
       |                                             |
+---------------+                             +---------------+
|  sansio/app   |                             |   scaffold    |
| (WSGI-agnostic|                             | (Rules, Views,|
| routing logic)|                             |  Endpoints)   |
+---------------+                             +---------------+
       |                                             |
+---------------+                             +---------------+
|  blueprints   |                             |    cli.py     |
| (Modular app  |                             | (Click CLI &  |
|  components)  |                             | App Factory)  |
+---------------+                             +---------------+
```

- **`src/flask/sansio/app.py` & `src/flask/sansio/scaffold.py`**: Sans-I/O base layers implementing route registration, template filters, error handlers, and blueprint attachment independent of WSGI I/O.
- **`src/flask/app.py`**: Concrete `Flask` application class implementing WSGI calling conventions (`__call__`), request context management, and response creation.
- **`src/flask/blueprints.py`**: Modular sub-application structuring for large-scale code organization.
- **`src/flask/ctx.py`**: Context locals management handling `AppContext` (`current_app`, `g`) and `RequestContext` (`request`, `session`).
- **`src/flask/cli.py`**: Command-line interface built on Click with dynamic application discovery and server runner.

---

## Installation & Getting Started

### Installation
```bash
pip install flask
```

### Quickstart
Create `app.py`:
```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
```

Run the development server:
```bash
flask run --debug
```

---

## Local Development & Testing

Flask uses [`uv`](https://docs.astral.sh/uv/) for fast, reproducible dependency management and testing.

### 1. Fresh Clone Setup
```bash
# Clone the repository
git clone https://github.com/riya292100/flasks.git
cd flasks

# Install dependencies and create virtual environment
uv sync --all-groups
```

### 2. Running Tests
```bash
# Run pytest test suite
uv run pytest

# Run tests with coverage enforcement (fail under 85%)
uv run pytest --cov=flask --cov-report=term-missing --cov-fail-under=85

# Run across all matrix environments via tox
uv run --group dev tox run
```

### 3. Code Quality & Type Checking
```bash
# Run linter and formatter checks
uv run ruff check .
uv run ruff format --check .

# Run static type analysis
uv run mypy
uv run pyright
```

---

## Environment Variables Reference

| Variable | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `FLASK_APP` | string | `None` / auto-discovery | Specifies the application module or factory function to load (e.g. `hello:create_app`). |
| `FLASK_DEBUG` | boolean (`1`/`0`) | `0` (False) | Enables debug mode, hot reloader, and the interactive Werkzeug debugger. |
| `FLASK_ENV` | string | `production` | *(Deprecated)* Application environment mode. Use `FLASK_DEBUG` instead. |
| `FLASK_SKIP_DOTENV` | boolean (`1`/`0`) | `0` (False) | When set to `1`, prevents automatic loading of `.env` and `.flaskenv` files. |
| `FLASK_RUN_HOST` | string | `127.0.0.1` | Default host interface to bind when running `flask run`. |
| `FLASK_RUN_PORT` | integer | `5000` | Default TCP port when running `flask run`. |
| `FLASK_RUN_CERT` | path | `None` | SSL/TLS certificate file path for HTTPS development server. |
| `FLASK_RUN_KEY` | path | `None` | SSL/TLS private key file path for HTTPS development server. |
| `YOURAPPLICATION_SETTINGS` | path | `None` | Common convention for file path to production configuration overrides. |

---

## Security Policy

Please review our [SECURITY.md](SECURITY.md) for supported versions, vulnerability reporting instructions, and the application threat model.

---

## Contributing & License

For guidelines on submitting pull requests and filing issues, see [CONTRIBUTING.rst](CONTRIBUTING.rst).

Flask is distributed under the [BSD 3-Clause License](LICENSE.txt).
