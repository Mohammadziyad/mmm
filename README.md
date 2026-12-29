نعم، جاهز للنسخ مباشرة في `README.md` (ويُفضّل حفظه بترميز **UTF-8** في VS Code أو Notepad حتى تظهر الحروف العربية والمربعات البرمجية بشكل سليم).

```markdown
# DevInsight AI Lite — Week 01 (Python Foundations)

A small Python utility that loads software issue records from JSON, validates them, searches by ID, sorts by priority, and prints a summary.

## Student Info
- **Name:** محمد زياد جرو (Mohammad)
- **GitHub Username:** Mohammadziyad
- **Collaborator:** `GhostReaperXX` (Pending Invite)
- **Repository Link:** https://github.com/Mohammadziyad/mmm

## Project Files
- `src/models.py`: Defines the `Issue` class and validation rules.
- `src/processor.py`: Handles loading, duplicate detection, search, sorting, and summary.
- `src/main.py`: Entry point to run the tool.
- `sample-data/issues.json`: Valid and invalid sample records for testing.

## Setup & How to Run
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\activate
   # Mac / Linux:
   source .venv/bin/activate

```

2. Run from repository root:
```bash
python src/main.py

```



## Week 02 — Requirements & Design

* Design document: [requirements-and-design.md](https://www.google.com/search?q=docs/week-02/requirements-and-design.md)

## Week 03 — Backend CRUD & Persistence (DevInsight AI Lite)

Implemented and verified the Week 03 FastAPI backend for **DevInsight AI Lite** with local SQLite persistence, repository hygiene rules, and API execution documentation.

### Deliverables & Evidence

* **Backend (`backend/`):** `main.py`, `models.py`, `schemas.py`, `database.py`, and `requirements.txt` (`a8fd696`).
* **Root `.gitignore`:** Excludes `.venv/`, `__pycache__/`, `*.py[cod]`, `*.db` (`devinsight_week03.db`), and `.env` (`f86096d`).
* **API Examples (`docs/week-03/api-examples.md`):** Documented `POST /issues` (`201`), `GET /issues/{id}` (`200`), `PATCH /issues/{id}` (`200`), `GET /issues/99999` (`404`), `POST /issues` validation error (`422`), `DELETE /issues/2` (`204`), and persistence across `uvicorn` restarts (`50f9f12`).

### Verification

* Repository: `https://github.com/Mohammadziyad/mmm` (branch `main`)
* Latest Week 03 Commit: `50f9f12`

## Week 04 — Full-Stack Web Application (DevInsight AI Lite)

* **Repository:** `https://github.com/Mohammadziyad/mmm`
* **Collaborators:** `Mohammadziyad`, `GhostReaperXX` (Pending Invite)
* **Stack:** FastAPI, Jinja2 templates (`base.html`, `index.html`, `issue_detail.html`), static assets (`styles.css`), SQLite persistence
* **Evidence:** `docs/week-04/ui-evidence.md`

### Run Locally

```cmd
cd /d "C:\Users\nopie\Desktop\week quest 3\mmm"
.venv\Scripts\uvicorn.exe backend.main:app --reload

```

## Week 05 — Issue-Category Classifier & Evaluation

* Label rules & data hygiene: `ml/labels.md`
* Data preparation & grouped split: `ml/prepare_data.py`
* Pipeline training, baseline comparison & error analysis: `ml/train_eval.py`
* Evaluation report: `docs/week-05/evaluation.md`

### Run Week 05 Locally

```cmd
cd /d "C:\Users\nopie\Desktop\week quest 3\mmm"
.venv\Scripts\python.exe ml\prepare_data.py
.venv\Scripts\python.exe ml\train_eval.py

```

## Live Deployment (Week 06)

* **Web App:** https://mmm-d349.onrender.com
* **Health Endpoint:** https://mmm-d349.onrender.com/health
* **Database:** Neon PostgreSQL (configured via `DATABASE_URL`, with local SQLite fallback)
* **Deployment Evidence:** `docs/week-06/deployment-evidence.md`

```
## Final Capstone Delivery (Week 07)
- **Contributors:** محمد زياد جرو (`@Mohammadziyad`) — Collaborator: `GhostReaperXX` (keep access/invite active)
- **Final Documentation:** `docs/week-07/final-delivery.md`
- **Live HTTPS App:** https://mmm-d349.onrender.com
- **Release Tag:** `v1.0.0-capstone`
- **Run & Test Commands:**
  ```cmd
  cd /d "C:\Users\nopie\Desktop\week quest 3\mmm"
  .venv\Scripts\python.exe -m pytest -q
  .venv\Scripts\uvicorn.exe backend.main:app --reload