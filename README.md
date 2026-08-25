# SecuScan — Vulnerability Checker Dashboard

A lightweight web dashboard built with **Flask** that runs three independent security checks — password strength, pending system updates, and self-reported user practices — and displays the results in real time.

Built as part of a remote internship at **Decodelabs**.

![status](https://img.shields.io/badge/status-active-brightgreen)
![python](https://img.shields.io/badge/python-3.13-blue)
![flask](https://img.shields.io/badge/flask-3.1-black)

---

## Features

- **Password Strength Checker** — analyzes length, character diversity (lowercase, uppercase, numbers, special characters), and flags common/leaked passwords, live as you type.
- **System Update Checker** — scans for pending package updates on the host machine.
- **User Practices Checker** — a short self-reported questionnaire (password sharing, clicking unknown links, screen locking) converted into a safety score.
- A dark, terminal-inspired dashboard showing all three checks side by side, with color-coded results.

---

## Tech stack

- **Backend**: Python 3, Flask
- **Frontend**: HTML, CSS, vanilla JavaScript (no framework)
- **Testing**: manually tested with Postman during development

---

## Project structure

```
.
├── app.py                     # Flask entry point — routes only
├── modules/
│   ├── password_checker.py    # Password scoring logic
│   ├── system_checker.py      # OS-aware system update scan
│   └── user_checker.py        # Self-reported risk questionnaire scoring
├── static/
│   ├── css/style.css
│   └── js/main.js
├── templates/
│   └── index.html
└── requirements.txt
```

---

## Usage

Dependencies are listed in `requirements.txt`. Set up a virtual environment, install them, then run:

```bash
python app.py
```

Flask will start a local development server and print the URL to open in your browser.

---

## API routes

| Route            | Method | Body (JSON)                                                              | Description                          |
|-------------------|--------|---------------------------------------------------------------------------|---------------------------------------|
| `/`               | GET    | —                                                                          | Serves the dashboard                  |
| `/check_password` | POST   | `{"password": "string"}`                                                  | Returns password strength analysis    |
| `/check_system`   | POST   | —                                                                          | Returns pending system update count   |
| `/check_users`    | POST   | `{"shares_password": bool, "clicks_unknown_links": bool, "locks_screen": bool}` | Returns a self-reported safety score |

---

## Known limitations

- **System update check is OS-dependent.** It currently supports:
  - **Linux (Debian/Ubuntu)** — via `apt list --upgradable`, forced to English output (`LANG=C`) to avoid locale-related parsing issues.

  - **Windows** — via PowerShell's `Get-HotFix`, which lists *recently installed* updates rather than *pending* ones (Windows does not expose a simple equivalent to `apt list --upgradable` without extra modules).

  - **macOS and other systems** — not supported; the route returns a clean `"Unsupported OS"` status instead of failing.

- **Password common-list check** matches exact strings only (e.g. `password123!` will not be flagged even though `password` is common). A short hardcoded list is used instead of a full leaked-password database (e.g. rockyou.txt) to keep the project lightweight and repo-friendly.

- **User Practices module is self-reported**, not an automated technical check — its accuracy depends entirely on honest answers. This is intentional and clearly labeled in both the API response (`"method": "self-reported"`) and the UI.

- This is a **learning/portfolio project**, not a production-grade security tool. The Flask development server is used as-is (`debug=True`) and should not be deployed publicly without a proper WSGI server.

---

## What I learned

- Structuring a Flask app with clear separation between routes (`app.py`) and business logic (`modules/`).
- Handling locale-dependent CLI output in Python (`subprocess` + `env=` to force `LANG=C`).
- Managing Python virtual environments correctly (and debugging the classic "wrong venv activated" mistake).
- Connecting a vanilla JS frontend to a Flask backend via `fetch()`, `POST` requests, and dynamic DOM updates.
- Testing API routes manually with Postman before building the frontend.

---