from pathlib import Path
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "week-05"
OUT_DIR.mkdir(parents=True, exist_ok=True)

SEED = 42

ROWS = [
    # ui
    ("g1", "Dashboard table overflows on mobile view", "ui"),
    ("g1", "Dashboard table overflows on mobile viewport", "ui"),
    ("g2", "Navbar links wrap awkwardly on small screens", "ui"),
    ("g3", "Button alignment broken inside issue card", "ui"),
    ("g4", "Static CSS fails to load with NotSameOrigin", "ui"),
    ("g5", "Modal backdrop stays visible after closing", "ui"),
    ("g6", "Search input loses focus after typing", "ui"),
    ("g7", "Empty state message clipped on narrow width", "ui"),
    ("g8", "Issue detail page missing back link spacing", "ui"),
    ("g9", "Dark mode contrast too low on badges", "ui"),
    # auth
    ("g10", "Login crash when password field is empty", "auth"),
    ("g10", "Login crashes on empty password submit", "auth"),
    ("g11", "JWT token expires immediately after refresh", "auth"),
    ("g12", "Unauthorized user can access admin route", "auth"),
    ("g13", "Password reset email link returns invalid", "auth"),
    ("g14", "Session cookie dropped after page reload", "auth"),
    ("g15", "OAuth callback fails with state mismatch", "auth"),
    ("g16", "Account locked after two failed attempts", "auth"),
    ("g17", "Role check rejects valid maintainer token", "auth"),
    ("g18", "Logout does not clear local session state", "auth"),
    # backend
    ("g19", "SQLite database locked during concurrent writes", "backend"),
    ("g19", "Database is locked on concurrent PATCH requests", "backend"),
    ("g20", "POST /issues returns 500 on malformed payload", "backend"),
    ("g21", "PATCH /issues ignores status validation error", "backend"),
    ("g22", "List issues query times out with large offset", "backend"),
    ("g23", "Foreign key constraint missing on delete", "backend"),
    ("g24", "Uvicorn worker leaks memory after retries", "backend"),
    ("g25", "TemplateResponse raises TypeError on startup", "backend"),
    ("g26", "CORS preflight rejected for allowed origin", "backend"),
    ("g27", "Transaction rollback skipped on IntegrityError", "backend"),
    # docs
    ("g28", "README missing local uvicorn run command", "docs"),
    ("g28", "README lacks uvicorn startup instructions", "docs"),
    ("g29", "API docs example payload uses old field name", "docs"),
    ("g30", "Week 04 evidence link points to wrong path", "docs"),
    ("g31", "Contributing guide omits .gitignore DB note", "docs"),
    ("g32", "Environment setup lists deprecated Python flag", "docs"),
    ("g33", "Changelog missing status enum values", "docs"),
    ("g34", "Architecture diagram label is misspelled", "docs"),
    ("g35", "Quickstart forgets virtual environment activation", "docs"),
    ("g36", "Error code table omits 422 response details", "docs"),
]


def main() -> None:
    df = pd.DataFrame(ROWS, columns=["group_id", "text", "label"])
    df["text"] = df["text"].fillna("").astype(str).str.strip()
    df = df[df["text"].str.len() > 0].copy()

    print("Total rows:", len(df))
    print("Missing values:\n", df.isna().sum())
    print("Exact duplicate texts:", int(df["text"].duplicated().sum()))
    print("Label counts:\n", df["label"].value_counts())

    # First split off test (20% of groups), then dev (20% of remaining groups)
    gss_test = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED)
    train_val_idx, test_idx = next(gss_test.split(df, df["label"], groups=df["group_id"]))
    train_val_df = df.iloc[train_val_idx].reset_index(drop=True)
    test_df = df.iloc[test_idx].reset_index(drop=True)

    gss_dev = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=SEED)
    train_idx, dev_idx = next(
        gss_dev.split(train_val_df, train_val_df["label"], groups=train_val_df["group_id"])
    )
    train_df = train_val_df.iloc[train_idx].reset_index(drop=True)
    dev_df = train_val_df.iloc[dev_idx].reset_index(drop=True)

    # Verify zero group overlap across splits
    train_groups = set(train_df["group_id"])
    dev_groups = set(dev_df["group_id"])
    test_groups = set(test_df["group_id"])
    assert train_groups.isdisjoint(dev_groups), "Leakage between train and dev"
    assert train_groups.isdisjoint(test_groups), "Leakage between train and test"
    assert dev_groups.isdisjoint(test_groups), "Leakage between dev and test"

    train_df.to_csv(OUT_DIR / "train.csv", index=False)
    dev_df.to_csv(OUT_DIR / "dev.csv", index=False)
    test_df.to_csv(OUT_DIR / "test.csv", index=False)

    print(f"Saved splits -> train={len(train_df)}, dev={len(dev_df)}, test={len(test_df)}")


if __name__ == "__main__":
    main()