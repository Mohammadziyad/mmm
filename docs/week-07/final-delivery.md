# Final Capstone Delivery — DevInsight AI Lite

- **Repository:** https://github.com/Mohammadziyad/mmm
- **Branch:** `main`
- **Release Tag:** `v1.0.0-capstone`
- **Latest Verified Commit SHA (before Week 08 docs):** `0061054`
- **Live URL (HTTPS):** https://mmm-d349.onrender.com
- **Health Endpoint:** https://mmm-d349.onrender.com/health (`{"status":"ok"}`)
- **Collaborator:** `GhostReaperXX` (Pending Invite — keep access enabled)
- **Deadline:** 1 January 2027

## 1. Requirements Audit Matrix
| Requirement | Status | Verification Evidence | Notes |
| --- | --- | --- | --- |
| Issue CRUD & persistence | Completed | `backend/main.py`, `backend/database.py`, `docs/week-06/deployment-evidence.md` | Verified on Neon PostgreSQL (`test week 6` created and persisted across Render redeploy `dep-dcppg88ae00c739e7adg`) |
| Full-stack web UI | Completed | `backend/templates/`, `backend/static/`, `docs/week-04/ui-evidence.md` | Create, list, filter/search, edit, delete |
| Automated API tests & CI | Completed | `tests/test_api.py`, `.github/workflows/ci.yml` | `pytest -v`: `1 passed, 1 warning in 0.90s` (`test_health_and_issues_crud`) |
| Issue-category classifier | Completed (Offline Eval) | `ml/prepare_data.py`, `ml/train_eval.py`, `ml/labels.md`, `docs/week-05/evaluation.md` | Run 1 evaluated against `DummyClassifier` baseline; not yet wired into live UI/API |
| Duplicate suggestions | Planned / Scope note | `ml/prepare_data.py` uses `group_id` for split hygiene | Online duplicate-suggestion endpoint is listed under Future Improvements |
| Validation & error checks | Completed | `404` / `422` responses in FastAPI (`docs/week-03/api-examples.md`) | Verified locally and during API testing |

## 2. Model Evaluation Summary (`docs/week-05/evaluation.md`)
- **Environment:** `pandas==3.1.2`, `scikit-learn==1.10.0`, `joblib==1.6.0`, `numpy==2.5.5`, `scipy==1.18.1` (seed `42`)
- **Dataset:** 40 synthetic/fictional rows (balanced: `ui=10`, `auth=10`, `backend=10`, `docs=10`), 0 missing values, 0 exact duplicate texts.
- **Split Strategy:** `GroupShuffleSplit` (`group_id`) before fitting `TfidfVectorizer` (`train=23`, `dev=9`, `test=8`).
- **Run 1 Results:**
  - `DummyClassifier (most_frequent)`: DEV Acc `0.2222`, Macro-F1 `0.0909`, Weighted-F1 `0.0808` | TEST Acc `0.0000`, Macro-F1 `0.0000`, Weighted-F1 `0.0000`.
  - `TF-IDF + LogisticRegression`: DEV Acc `0.2222`, Macro-F1 `0.0909`, Weighted-F1 `0.0808` | TEST Acc `0.0000`, Macro-F1 `0.0000`, Weighted-F1 `0.0000`.
- **TEST Confusion Matrix (`['auth', 'backend', 'docs', 'ui']`):** `[[0, 0, 0, 0], [3, 0, 0, 0], [2, 0, 0, 0], [2, 1, 0, 0]]`
- **Root Cause & Error Analysis:** Small training set (`train=23`) with `(1, 2)` n-grams caused sparse features, and unstratified `GroupShuffleSplit` placed zero `auth` samples in `TEST` (`support=0`), causing the model to collapse toward `auth` (7 predicted `auth`, 1 predicted `backend`).

## 3. Automated Test Evidence (`pytest -v`)
- **Environment:** Python `3.14.10`, `pytest-9.2.0` (Windows)
- **Result:** `tests/test_api.py::test_health_and_issues_crud PASSED [100%]` — **`1 passed, 1 warning in 0.90s`**
- **Warning:** `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead.`

## 4. Individual Contribution & Commit Log
- **محمد زياد جرو (`@Mohammadziyad`):**
  - `0061054` — `docs(week-06): update README and add deployment evidence`
  - `36e6f3a` — `docs(week-06): add Render/Neon deployment evidence and live URL`
  - `3858ad2` — `fix(week-06): add psycopg[binary] for Render`
  - `e9b4883` — `fix(week-06): move health route to main and update requirements`
  - `4fafff7` — `Create ci.yml`
  - `434d199` — `feat(week-06): add health endpoint and database URL config`
  - `6f19dd5` — `feat(week-06): add pytest, GitHub Actions CI, /health, and Postgres config`
  - `ed32a47` — `feat(week-06): add pytest, GitHub Actions CI, /health, and Postgres config`

## 5. Known Limitations & Future Improvements
- **Known Limitations:**
  - Render Free instances spin down after inactivity (cold-start delay on initial requests).
  - Run 1 classifier suffers from small sample size (`n=40`) and unstratified group splitting (`auth` support=0 in TEST).
  - Classifier inference and duplicate suggestions are not yet exposed in the live Render UI/API.
  - Collaborator `GhostReaperXX` invitation status should be kept active and verified before submission.
- **Future Improvements:**
  - Expand synthetic dataset to 80–100 diverse examples (20–25 per class) with stratified group splitting.
  - Tune `class_weight="balanced"` using `DEV` only.
  - Add online prediction/duplicate-suggestion endpoints, authentication/RBAC, and Alembic migrations.

## 6. Fresh Clone & Demo Checklist
1. Fresh-clone `https://github.com/Mohammadziyad/mmm`, install `backend/requirements.txt` + `pytest` + `httpx`, and run `pytest -q`.
2. Verify no `.env`, secrets, database files, or `.venv/` are tracked in Git.
3. Demo on `https://mmm-d349.onrender.com`: `/health`, create issue, status update, search/filter, offline ML evaluation (`docs/week-05/evaluation.md`), and `404`/`422` validation rejection.