import json
from pathlib import Path
from src.models import Issue

PRIORITY_RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3}


def load_issues(file_path: Path) -> tuple[list[Issue], dict[str, Issue], list[str]]:
    raw_data = json.loads(file_path.read_text(encoding="utf-8"))
    if not isinstance(raw_data, list):
        raise ValueError("JSON root must be a list of issues")

    seen_ids: set[str] = set()
    by_id: dict[str, Issue] = {}
    valid_issues: list[Issue] = []
    errors: list[str] = []

    for index, item in enumerate(raw_data, start=1):
        try:
            issue = Issue(
                issue_id=str(item.get("issue_id", "")),
                title=str(item.get("title", "")),
                priority=str(item.get("priority", "")),
                status=str(item.get("status", "")),
            )
            issue.validate()

            if issue.issue_id in seen_ids:
                raise ValueError(f"Duplicate issue_id: {issue.issue_id}")

            seen_ids.add(issue.issue_id)
            by_id[issue.issue_id] = issue
            valid_issues.append(issue)
        except Exception as exc:
            errors.append(f"Row {index}: {exc}")

    return valid_issues, by_id, errors


def search_by_id(by_id: dict[str, Issue], issue_id: str) -> Issue | None:
    return by_id.get(issue_id)


def sort_by_priority(issues: list[Issue]) -> list[Issue]:
    return sorted(issues, key=lambda x: (PRIORITY_RANK[x.priority], x.issue_id))


def build_summary(issues: list[Issue], errors: list[str]) -> dict[str, object]:
    by_status: dict[str, int] = {}
    for issue in issues:
        by_status[issue.status] = by_status.get(issue.status, 0) + 1

    return {
        "valid_count": len(issues),
        "error_count": len(errors),
        "by_status": by_status,
    }