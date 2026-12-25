# Week 03 — API Examples & Persistence Evidence

## POST /issues -> 201
Request:
{"title": "Login crash", "priority": "high"}

Response:
{
  "id": 2,
  "title": "Login crash",
  "priority": "high",
  "status": "OPEN",
  "ai_state": "PENDING_RETRY",
  "created_at": "2026-12-25T08:32:50.563767"
}

## GET /issues/{issue_id} -> 200
Request: issue_id = 2
Response: returns persisted issue #2.

## PATCH /issues/{issue_id} -> 200
Request: issue_id = 2 with updated fields.
Response: returns updated issue #2.

## GET /issues/99999 -> 404
Response: {"detail": "Issue not found"}

## POST /issues (empty title) -> 422
Response: validation error (`string_too_short`, `min_length: 3`).

## DELETE /issues/2 -> 204
Response: No Content (verified after restart persistence check).