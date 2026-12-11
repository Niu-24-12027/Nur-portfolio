# Nurani Ansari — Portfolio + Enter Data Studio (Python + SQLite)

A clean, minimalist light portfolio tailored to Nurani Ansari's resume, backed by a zero-dependency **Python + SQLite** server with a built-in **Enter Data Studio** (`/admin`) to add and update all information dynamically.

## Files

- `index.html` & `script.js` — Main portfolio rendering Profile, Projects, Skills & Certification, Education Timeline, About & Personal Details, and Contact Form from `/api/portfolio` (with static fallback when opened via `file://`).
- `admin.html` & `admin.js` — **Enter Data Studio** (`/admin`) to edit Profile/Contact/Certification, add or delete Projects, Skills, Education entries, and view/delete Contact Messages.
- `styles.css` — Shared minimalist light design system, responsive layouts, and print-ready resume styles.
- `database.py` — SQLite schema (`profile`, `skills`, `education`, `projects`, `contact_messages`) and CRUD helpers (`portfolio.db`).
- `app.py` — Python standard-library HTTP server serving static assets and JSON CRUD APIs.
- `tests/test_app.py` — Automated unit and HTTP handler tests.

## Run in VS Code / Terminal

```powershell
python app.py
```

- **Live Portfolio:** `http://127.0.0.1:8000`
- **Enter Data Studio:** `http://127.0.0.1:8000/admin` (or click **Enter Data** in the navbar)

> Note: `/admin` has no login gate because it is designed for local data entry before hosting publicly.

### Useful Commands

```powershell
# Initialize/seed portfolio.db without starting the server
python app.py --init-only

# View saved contact messages in terminal
python app.py --messages

# Run automated tests
python -m unittest discover -s tests -v
```
