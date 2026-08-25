# Security Policy & Threat Model

## Supported Versions

Only the latest release series receives active security updates and patches. We strongly recommend all users upgrade to the latest minor/patch release of Flask.

| Version | Supported          |
| ------- | ------------------ |
| 3.1.x   | :white_check_mark: |
| 3.0.x   | :x:                |
| 2.3.x   | :x:                |
| < 2.3   | :x:                |

---

## Reporting a Vulnerability

If you discover a security vulnerability in Flask or any Pallets project, please report it responsibly:

- **Security Contact**: Email `security@palletsprojects.com` or report via [GitHub Security Advisories](https://github.com/pallets/flask/security/advisories/new).
- **Please DO NOT** open a public issue or discussion for an unpatched vulnerability.
- Include a reproducible proof-of-concept (PoC), steps to reproduce, and impact analysis.

### Coordinated Disclosure Timeline

- **Initial Response**: Within 48 hours of receipt.
- **Triage & Patch Development**: Typically within 7–14 days.
- **CVE Assignment & Release**: Coordinated with reporter prior to public disclosure.

---

## Threat Model & Security Architecture

Flask is a WSGI web framework library designed to execute within Python application environments. Below are the key security surfaces, trust boundaries, and threat mitigation strategies.

### 1. Client-Side Session Signing (`src/flask/sessions.py`)
- **Mechanism**: The default session implementation (`SecureCookieSessionInterface`) uses itsdangerous / HMAC-SHA1/SHA256 with timestamping to serialize and sign cookie payloads on the client side.
- **Threat Vector**:
  - *Secret Key Compromise*: If `app.secret_key` or `SECRET_KEY` uses weak or default values (e.g. `'development key'`), attackers can forge arbitrary session cookies and tamper with session data.
  - *Data Confidentiality*: Signed session cookies are tamper-evident but **not encrypted** by default. Sensitive secrets (e.g., raw passwords, API keys) must never be stored in plain session cookies.
- **Mitigation & Best Practices**:
  - Enforce strong, cryptographically secure keys (e.g., `python -c 'import secrets; print(secrets.token_hex())'`).
  - Use `SESSION_COOKIE_SECURE = True`, `SESSION_COOKIE_HTTPONLY = True`, and `SESSION_COOKIE_SAMESITE = 'Lax'` or `'Strict'` in production.

### 2. CLI App Discovery & Code Execution (`src/flask/cli.py`)
- **Mechanism**: The Flask CLI discovery routines (`find_best_app`, `locate_app`) dynamically import and inspect Python modules specified via `FLASK_APP` or command-line arguments to find application factories.
- **Threat Vector**:
  - *Untrusted Module Import*: Running `flask run` or CLI commands in an untrusted directory containing malicious Python files (or `sys.path` poisoning) can execute arbitrary code during import time.
- **Mitigation & Best Practices**:
  - Only execute the Flask CLI from trusted working directories with controlled `PYTHONPATH`.
  - Application factory functions should avoid side-effects during import.

### 3. Template Injection & Cross-Site Scripting (XSS) (`src/flask/templating.py`)
- **Mechanism**: Flask integrates Jinja2 with auto-escaping enabled by default for `.html`, `.htm`, `.xml`, and `.xhtml` templates.
- **Threat Vector**:
  - Passing unescaped user input through `render_template_string` or explicitly disabling auto-escaping (`| safe` filter) creates Server-Side Template Injection (SSTI) or XSS vulnerabilities.
- **Mitigation & Best Practices**:
  - Never render user input directly with `render_template_string`. Use parameterized `render_template` with external template files.

### 4. Input Validation & Request Parameter Handling (`src/flask/wrappers.py`)
- **Mechanism**: Incoming requests are parsed via Werkzeug's `Request` object.
- **Threat Vector**:
  - Large payload Denial of Service (DoS) attacks via unbounded memory consumption during file uploads or JSON body parsing.
- **Mitigation & Best Practices**:
  - Configure `MAX_CONTENT_LENGTH` to cap maximum incoming request body size.
