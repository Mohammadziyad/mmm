from pathlib import Path
from src.processor import build_summary, load_issues, search_by_id, sort_by_priority


def main() -> None:
    data_path = Path("sample-data/issues.json")
    if not data_path.exists():
        print("No sample data file found.")
        return

    valid_issues, by_id, errors = load_issues(data_path)

    print("=== Sorted Valid Issues ===")
    for issue in sort_by_priority(valid_issues):
        print(f"- [{issue.priority}] {issue.issue_id}: {issue.title} ({issue.status})")

    print("\n=== Search Example ===")
    found = search_by_id(by_id, "ISS-3")
    print(found if found else "Not found")

    print("\n=== Validation Errors ===")
    for err in errors:
        print(f"- {err}")

    print("\n=== Summary ===")
    print(build_summary(valid_issues, errors))


if __name__ == "__main__":
    main()