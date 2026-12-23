# DevInsight AI Lite — Week 02: Requirements & Design

- **Deadline:** 1 January 2027
- **Starting Point:** Week 01 Python issue-processing utility (validation, duplicate detection, search, sorting, summary, and Big-O note)

## 1. Users & Main Workflow
- **Roles:** Reporter (submits issue), Reviewer/Assignee (triages, updates status), Maintainer (monitors backlog & releases).
- **Happy Path:** Submit issue -> Validate fields -> Run AI Lite suggestion -> Review & update status -> Resolve.
- **Failure Paths:**
  - Missing title / invalid priority / duplicate ID: reject creation and return a clear validation error.
  - AI Lite timeout or error: keep the issue saved with `ai_state = PENDING_RETRY` instead of losing data.
  - Unauthorized or invalid status jump: block transition and log the rejected attempt.

## 2. Software Requirements Specification (SRS)

### Functional Requirements
| ID | Requirement | Testable Acceptance Condition |
| :--- | :--- | :--- |
| FR-01 | Create and validate issue record | Rejects empty title, invalid priority, or duplicate ID; returns issue ID on valid input |
| FR-02 | AI Lite triage & summary suggestion | Produces editable label/summary suggestion; falls back cleanly on error |
| FR-03 | Review & status transition | Updates status and appends actor + timestamp to audit history |
| FR-04 | Search, sort & summary | Matches Week 01 sample-data outputs for valid and boundary cases |

### Non-Functional Requirements
| ID | Quality Constraint | Measurable Condition |
| :--- | :--- | :--- |
| NFR-01 | Performance | Local read/validate/sort operations stay within measured baseline and preserve Week 01 Big-O note |
| NFR-02 | Reliability / Safe Fallback | AI failure never drops an issue record; marks retry state |
| NFR-03 | Security & Repo Hygiene | Auth checks on mutations; no secrets, private data, or venv folders in Git |
| NFR-04 | Maintainability | Clear separation between UI/CLI, core logic, storage, and AI adapter |

## 3. User Stories, Acceptance Criteria & Backlog
| Priority | ID | User Story | Visible Acceptance Result |
| :--- | :--- | :--- | :--- |
| P1 | US-01 | As a reporter, I want to submit a validated issue | Issue appears in list with `OPEN` status |
| P1 | US-02 | As a reviewer, I want to update issue status and assignee | Status badge and history entry update immediately |
| P2 | US-03 | As a reviewer, I want an AI Lite triage draft | Suggestion panel appears with accept/edit controls |
| P3 | US-04 | As a maintainer, I want to filter by priority and status | Displayed cards narrow to matching records only |

## 4. Diagrams

### Use-Case View
```mermaid
flowchart LR
  Reporter((Reporter)) --> UC1[Submit Issue]
  Reviewer((Reviewer)) --> UC2[Review & Update Status]
  Reviewer --> UC3[Search, Sort & Filter]
  AI((AI Lite)) -.->|optional/async| UC4[Suggest Triage & Summary]
  UC1 --> DB[(Issue Store)]
  UC2 --> DB
