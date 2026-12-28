# Week 05 Label Rules — Issue-Category Classifier

- **Source / License:** Synthetic / fictional software issue examples created locally for DevInsight AI Lite training (no PII, credentials, or private repository data).
- **Split Strategy:** Grouped train/dev/test split (`group_id`) before vectorization so duplicate or near-identical reports stay in the same partition and never leak across splits.

## Categories
1. `ui` — Layout, CSS/Bootstrap styling, responsive tables, templates, static assets, client-side rendering.
2. `auth` — Login failures, session expiration, token validation, RBAC/permissions, password reset.
3. `backend` — FastAPI routes, SQLAlchemy/SQLite errors, timeouts, 500 responses, serialization/validation bugs.
4. `docs` — README gaps, outdated setup steps, OpenAPI descriptions, missing evidence links.

## Precedence Rule
If a report mentions both UI and API, assign the category of the primary root cause; if ambiguous, document it in error analysis rather than guessing silently.