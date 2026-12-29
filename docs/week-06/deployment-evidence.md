# Week 06 Deployment Evidence — DevInsight AI Lite

- **Repository:** https://github.com/Mohammadziyad/mmm
- **Branch:** `main`
- **Live URL:** https://mmm-d349.onrender.com
- **Health Check:** https://mmm-d349.onrender.com/health -> `{"status":"ok"}`
- **Latest Render Deploy ID:** `dep-dcppg88ae00c739e7adg` (duration `41.2s`, `Dec 29, 2026 at 2:23:13 PM GMT+3`, status: `Live`)
- **Initial Working Deploy ID:** `dep-dcppdlgae00c739dvmgk` (duration `46.9s`, `Dec 29, 2026 at 2:17:42 PM GMT+3`)
- **Source Commit:** `3858ad2` (`fix(week-06): add psycopg[binary] for Render`)
- **Database:** Neon PostgreSQL (`DATABASE_URL`, pooled connection, `sslmode=require`)
- **GitHub Actions CI Run:** <paste-actions-run-url>

## Persistence Verification
1. Created test issue `test week 6` (`ID: 1`, `medium`, `OPEN`) on `https://mmm-d349.onrender.com/`.
2. Triggered **Manual Deploy -> Deploy latest commit** on Render (`dep-dcppg88ae00c739e7adg`).
3. Refreshed the application UI and confirmed `test week 6` remained persisted in Neon.

## Security & Notes
- Rotated the `neondb_owner` password in Neon and updated `DATABASE_URL` in Render after the earlier screenshot exposure.
- Free-tier Render instances may spin down during inactivity, causing a cold-start delay on the first request.