from dataclasses import dataclass

VALID_PRIORITIES = {"low", "medium", "high", "critical"}
VALID_STATUSES = {"open", "in_progress", "closed"}


@dataclass
class Issue:
    issue_id: str
    title: str
    priority: str
    status: str

    def validate(self) -> None:
        if not self.issue_id.strip():
            raise ValueError("Missing issue_id")
        if not self.title.strip():
            raise ValueError(f"Missing title for {self.issue_id}")

        priority_clean = self.priority.strip().lower()
        status_clean = self.status.strip().lower()

        if priority_clean not in VALID_PRIORITIES:
            raise ValueError(f"Invalid priority '{self.priority}' for {self.issue_id}")
        if status_clean not in VALID_STATUSES:
            raise ValueError(f"Invalid status '{self.status}' for {self.issue_id}")

        self.priority = priority_clean
        self.status = status_clean