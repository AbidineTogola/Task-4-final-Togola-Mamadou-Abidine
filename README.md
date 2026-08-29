# SecPulse — Vulnerability Checker Dashboard

A web dashboard built with **Flask** that audits a machine's security posture — password strength, system hardening (updates, firewall, disk encryption, admin accounts), and self-reported user practices — and displays the results in real time.

Built as the final project of a remote cybersecurity internship at **Decodelabs**. Includes both the tool itself and a real audit of the author's own machine, delivered as a separate one-page vulnerability report.

![status](https://img.shields.io/badge/status-active-brightgreen)
![python](https://img.shields.io/badge/python-3.13-blue)
![flask](https://img.shields.io/badge/flask-3.1-black)

---

## Features

- **Password Strength Checker** — analyzes length, character diversity, and flags common/leaked passwords, live as you type.
- **System Audit** — four checks on the host machine:
  - Pending package updates
  - Firewall status (INPUT chain rules)
  - Disk encryption (LUKS detection)
  - Admin account count (`sudo` group membership)
- **User Practices Checker** — a 6-question self-reported checklist (password sharing, unknown links, screen locking, plaintext password storage, unknown USB devices, unverified urgent requests) converted into a safety score.
- A dark, terminal-inspired dashboard showing all three checks side by side, with color-coded results.

---

## Real machine audit

Beyond the dashboard, this project includes an actual security audit of the author's own machine, as required by the internship brief. Three confirmed vulnerabilities were found, two were remediated, and one was documented as a recommendation. Full findings, remediation steps and before/after proof are in [`vulnerability_report.pdf`](./vulnerability_report.pdf) (also available as [`.docx`](./vulnerability_report.docx)).

| Finding | Status |
|---|---|
| 17 pending package updates | ✅ Remediated (`apt update && apt upgrade`) |
| No active firewall (empty INPUT chain) | ✅ Remediated (`ufw` installed & enabled) |
| System disk not encrypted (no LUKS) | 📋 Documented, not remediated (would require OS reinstall) |

Checks that passed without issue: single sudo account, no guest account, screen auto-lock, no plaintext-stored credentials, MFA active on GitHub, no unknown USB usage.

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
│   ├── system_checker.py      # Updates, firewall, encryption, admin accounts
│   └── user_checker.py        # Self-reported risk questionnaire scoring
├── static/
│   ├── css/style.css
│   └── js/main.js
├── templates/
│   └── index.html
├── vulnerability_report.docx   # One-page audit report of the author's own machine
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
| `/check_system`   | POST   | —                                                                          | Returns updates, firewall, encryption and admin account status |
| `/check_users`    | POST   | `{"shares_password": bool, "clicks_unknown_links": bool, "locks_screen": bool, "stores_passwords_plain_text": bool, "uses_unknown_usb": bool, "no_identity_verification": bool}` | Returns a self-reported safety score |

---

## Known limitations

- **Firewall check requires root.** `iptables -L INPUT` needs elevated privileges to return real data. To avoid blocking Flask on a `sudo` password prompt, the app runs the command *without* `sudo` — if it fails due to permissions, the route returns `"status": "Unknown"` instead of a false result. The actual firewall status must be confirmed manually with `sudo ufw status` (as done for the audit above).
- **Disk encryption is detected but not fixable at runtime.** Enabling LUKS on an already-installed system is a heavy, risky operation (effectively a reinstall). The dashboard reports the finding; remediation is a manual, planned decision documented in the report.
- **System update check is OS-dependent:**
  - **Linux (Debian/Ubuntu)** — via `apt list --upgradable`, forced to English output (`LANG=C`) to avoid locale-related parsing issues.
  - **Windows** — via PowerShell's `Get-HotFix`, which lists *recently installed* updates rather than *pending* ones (no simple equivalent to `apt list --upgradable` without extra modules). Firewall, encryption and admin-account checks are not yet implemented for Windows.
  - **macOS and other systems** — not supported; the route returns a clean `"Unsupported OS"` status instead of failing.
- **Password common-list check** matches exact strings only (e.g. `password123!` will not be flagged even though `password` is common). A short hardcoded list is used instead of a full leaked-password database (e.g. rockyou.txt) to keep the project lightweight and repo-friendly.
- **User Practices module is self-reported**, not an automated technical check — its accuracy depends entirely on honest answers. This is intentional and clearly labeled in both the API response (`"method": "self-reported"`) and the UI.
- **MFA and Shadow IT were checked manually**, not automated in the dashboard (GitHub 2FA status, `snap list` inventory) — both are documented in the report rather than exposed as API routes.
- **CVSS scores in the report are estimates** based on the nature of each finding, not calculated with the official CVSS calculator.
- This is a **learning/portfolio project**, not a production-grade security tool. The Flask development server is used as-is (`debug=True`) and should not be deployed publicly without a proper WSGI server.

---

## What I learned

- Structuring a Flask app with clear separation between routes (`app.py`) and business logic (`modules/`).
- Handling locale-dependent CLI output in Python (`subprocess` + `env=` to force `LANG=C`).
- Managing Python virtual environments correctly (and debugging the classic "wrong venv activated" mistake).
- Connecting a vanilla JS frontend to a Flask backend via `fetch()`, `POST` requests, and dynamic DOM updates.
- Testing API routes manually with Postman before building the frontend.
- The gap between what a tool can automate (technical checks) and what still requires human judgment or elevated privileges (firewall rules, encryption decisions, social engineering awareness).
- Conducting and documenting a real security audit: diagnosis, remediation, and verification.

---

## Author

Mamadou Abidine Togola 