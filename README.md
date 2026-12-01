# FocusFlow - Backend API

REST API for FocusFlow, a productivity app for tasks, projects, notes and GitHub activity. The React frontend is in a separate repository: **[https://github.com/mohamedissac2024-oss/focusflow.git]**.

## Tech stack
Python, Flask (blueprints), Flask-SQLAlchemy, SQLite (PostgreSQL recommended for deployment), Flask-JWT-Extended / python-jose, Flask-CORS, cryptography (Fernet), pytest

## Features
- Auth with a JWT in an httpOnly cookie; passwords are hashed
- Tasks, projects and notes, each scoped to the logged-in user
- GitHub account connection; tokens stored encrypted
- Change password and forgot/reset password (hashed 6-digit code, 10-minute expiry, 5 attempts, emailed link)

## Getting started
Requires Python 3.10+.

```bash
git clone <this-repo-url>
cd <repo-folder>
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run

```bash
python main.py
```


```
FERNET_KEY=<generate with: python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())">
FRONTEND_URL=http://localhost:5173
# Optional: real password-reset emails (without SMTP_HOST the code prints in the terminal)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=you@gmail.com
SMTP_PASSWORD=<gmail app password>
```


Run the server (port 5000):

```bash
flask --app app.main run --port 5000
```

The database tables are created automatically on startup. If you change a column on an existing table, delete `instance/focusflow.db` and restart.

## API overview

All routes are served under `/api` and need a logged-in user unless stated. List the exact routes for your version with:

```bash
python -c "from main import app; [print(r.rule, sorted(r.methods)) for r in app.url_map.iter_rules()]" | sort
```

| Area | Routes |
|---|---|
| Auth | `POST /api/register`, `POST /api/login`, `POST /api/logout` (public), `GET/PUT /api/me` |
| Passwords | `POST /api/change-password` (logged in), `POST /api/forgot-password` and `POST /api/reset-password` (public) |
| Projects | `/api/projects` (list, create, update, delete) |
| Tasks | `/api/tasks` (list, create, update, delete) |
| Notes | `/api/notes` (list, create, update, delete) |
| Focus | `POST /api/log-focus` |
| Analytics | `/api/analytics/...` (summary, trends) |
| GitHub | `/api/github/...` (connect, disconnect, repositories, commits, issues, pulls) |

Requests without a valid login receive `401`.

## Passwords and authentication

Passwords must have at least 8 characters, one uppercase letter, one lowercase letter, one number and one special character. `validate_password` in `app/routers/auth.py` enforces this on register, change password and reset password.

- **Change password:** requires the current password, a new password that meets the rules, and a matching confirmation. The new password must differ from the current one.
- **Forgot password:** `POST /api/forgot-password` creates a 6-digit one-time code, stores only its hash in the `PasswordReset` table, and emails the code with a link to the frontend reset page. Codes expire after 10 minutes and are locked after 5 wrong attempts. The response is identical whether or not the email exists, so accounts cannot be probed.
- **Reset password:** `POST /api/reset-password` takes the email, code, new password and confirmation.


## Testing
```bash
pytest
```

## Notes
- CORS only allows the frontend origin `http://localhost:5173`; update it when deploying.
- Deployed on separate domains, cookies need `SameSite=None` and `Secure`.
- Do not commit `.env` or `instance/focusflow.db`.

## Team
Barbara Oktoi, Derrick Nyamao, Brian Oduor, Musa, Mohamed Issack
