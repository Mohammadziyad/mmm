# Week 04 UI Evidence — DevInsight AI Lite

- **Repository:** https://github.com/Mohammadziyad/mmm
- **Collaborators:** `Mohammadziyad`, `GhostReaperXX` (Pending Invite)
- **Base URL:** `http://127.0.0.1:8000/`
- **API Docs (Swagger UI):** `http://127.0.0.1:8000/docs`
- **Issue Detail Page:** `http://127.0.0.1:8000/issues/ui/2`
- **Tech Stack:** FastAPI, Jinja2 Templates (`base.html`, `index.html`, `issue_detail.html`), Static Assets (`app.js`, `styles.css`), SQLite (excluded from Git via `.gitignore`)

## Run Instructions

```cmd
cd /d "C:\Users\nopie\Desktop\week quest 3\mmm"
.venv\Scripts\uvicorn.exe backend.main:app --reload

Verified UI Scenarios
Home Page & Initial Data Render (/)

Fixed TemplateResponse compatibility with the installed Starlette/FastAPI version in backend/main.py.

Replaced external Bootstrap CDN with local responsive stylesheet backend/static/styles.css to resolve net::ERR_BLOCKED_BY_RESPONSE.NotSameOrigin.

Verified initial issues load dynamically via backend/static/app.js from GET /issues.

Screenshot: ![Home Page](screenshots/01-home.png)

Create Issue & Empty Filter State

Created issue #2 (Dashboard table overflows on mobile view, priority medium, status OPEN).

Confirmed success banner: Issue #2 created successfully.

Filtered by IN_PROGRESS and confirmed empty state message: No matching issues found.

Screenshot: ![Create and Empty Filter](screenshots/02-create-and-filter-empty.png)

Reset Filter & Display All Issues

Clicked Reset and confirmed both #2 (Dashboard table overflows on mobile view) and #1 (Login crash) are displayed.

Screenshot: ![After Reset](screenshots/03-after-reset.png)

Delete Issue & SQLite Persistence

Deleted a previous test issue (#2: abb) and reloaded the page to verify persistence in SQLite (only #1: Login crash remained).

Screenshot: ![After Delete](screenshots/04-after-delete.png)

OpenAPI / Swagger UI (/docs)

Verified all UI and CRUD endpoints (GET /, GET /issues/ui/{issue_id}, GET /issues, POST /issues, GET /issues/{issue_id}, PATCH /issues/{issue_id}, DELETE /issues/{issue_id}).

Screenshot: ![API Docs](screenshots/05-api-docs.png)

Issue Detail View & Responsive Layout (أضف اللقطات قبل الرفع النهائي)

Detail page: ![Issue Detail](screenshots/06-issue-detail.png)

Narrow/Mobile viewport: ![Mobile View](screenshots/07-mobile-view.png)

Git Hygiene Checklist
[x] .venv/ is excluded from Git.

[x] *.db SQLite database files are excluded from Git.

[x] Screenshot filenames match the relative paths referenced above.