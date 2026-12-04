# Security Policy

## Reporting a Vulnerability

Please do **not** report security vulnerabilities through public GitHub issues.

Instead, report vulnerabilities privately via GitHub Security Advisories for this repository:

- Navigate to the **Security** tab of `Ethan-da-Tech-Wizard/tiny_dancer`
- Select **Advisories** → **Report a vulnerability**

Include a clear description of the issue, reproduction steps, affected files or endpoints, and any suggested mitigation.

## Security Model & Scope

Tiny Dancer is designed as a **local-only** workspace bound to `127.0.0.1:3210`:

- **Authentication & CSRF protection:** API, OpenAI-compatible, and artifact routes require a per-install random token (`run/access-token`, mode `0600`) via an `HttpOnly; SameSite=Strict` cookie or `Authorization: Bearer` header, plus strict `Host` and `Origin` validation.
- **SSRF protection:** Outbound `fetch_json` requests validate target hosts and every redirect hop against loopback, private, link-local, and reserved IP ranges (`app/url_guard.py`).
- **Execution boundary:** Local agent tools (`shell`, `write_file`, `apply_patch`, `browser`, `desktop`) intentionally execute with the local user's permissions on the host machine and are not OS-sandboxed.
- **Publication boundary:** `scripts/export_github.py` strips local runtime state, credentials, and raw transcripts before publishing snapshots.
