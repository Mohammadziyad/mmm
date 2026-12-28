import json
from pathlib import Path
import joblib
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "week-05"
ART_DIR = ROOT / "artifacts" / "week-05"
ART_DIR.mkdir(parents=True, exist_ok=True)

SEED = 42


def eval_predictions(y_true, y_pred, name: str, labels: list[str]) -> dict:
    acc = accuracy_score(y_true, y_pred)
    macro_f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)
    weighted_f1 = f1_score(y_true, y_pred, average="weighted", zero_division=0)
    precision = precision_score(y_true, y_pred, average="macro", zero_division=0)
    recall = recall_score(y_true, y_pred, average="macro", zero_division=0)
    report = classification_report(y_true, y_pred, labels=labels, output_dict=True, zero_division=0)
    cm = confusion_matrix(y_true, y_pred, labels=labels).tolist()

    print(f"\n=== {name} ===")
    print(f"Accuracy: {acc:.4f} | Macro-F1: {macro_f1:.4f} | Weighted-F1: {weighted_f1:.4f}")
    print(classification_report(y_true, y_pred, labels=labels, digits=4, zero_division=0))
    print("Confusion Matrix (rows=true, cols=pred) labels=", labels)
    print(cm)

    return {
        "accuracy": acc,
        "macro_precision": precision,
        "macro_recall": recall,
        "macro_f1": macro_f1,
        "weighted_f1": weighted_f1,
        "per_class": report,
        "confusion_matrix": cm,
    }


def main() -> None:
    train_df = pd.read_csv(DATA_DIR / "train.csv")
    dev_df = pd.read_csv(DATA_DIR / "dev.csv")
    test_df = pd.read_csv(DATA_DIR / "test.csv")

    labels = sorted(train_df["label"].unique().tolist())

    # 1. Majority-class baseline (fitted on train only)
    baseline = DummyClassifier(strategy="most_frequent", random_state=SEED)
    baseline.fit(train_df["text"], train_df["label"])
    base_dev_pred = baseline.predict(dev_df["text"])
    base_test_pred = baseline.predict(test_df["text"])

    base_dev_metrics = eval_predictions(dev_df["label"], base_dev_pred, "Baseline (DEV)", labels)
    base_test_metrics = eval_predictions(test_df["label"], base_test_pred, "Baseline (TEST)", labels)

    # 2. TF-IDF + Logistic Regression pipeline (fitted on train only)
    model = Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),
            ("clf", LogisticRegression(max_iter=1000, random_state=SEED)),
        ]
    )
    model.fit(train_df["text"], train_df["label"])

    dev_pred = model.predict(dev_df["text"])
    test_pred = model.predict(test_df["text"])

    model_dev_metrics = eval_predictions(dev_df["label"], dev_pred, "TF-IDF + LogReg (DEV)", labels)
    model_test_metrics = eval_predictions(test_df["label"], test_pred, "TF-IDF + LogReg (TEST)", labels)

    # Error analysis on test set
    errors = []
    for text, true_label, pred_label in zip(test_df["text"], test_df["label"], test_pred):
        if true_label != pred_label:
            errors.append({"text": text, "true": true_label, "pred": pred_label})

    print("\n=== TEST Errors ===")
    if not errors:
        print("No errors on test set.")
    else:
        for err in errors:
            print(f"- true={err['true']} | pred={err['pred']} | text={err['text']}")

    joblib.dump(model, ART_DIR / "model.joblib")

    metrics = {
        "seed": SEED,
        "labels": labels,
        "splits": {"train": len(train_df), "dev": len(dev_df), "test": len(test_df)},
        "baseline_dev": base_dev_metrics,
        "baseline_test": base_test_metrics,
        "model_dev": model_dev_metrics,
        "model_test": model_test_metrics,
        "test_errors": errors,
    }
    (ART_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"\nSaved model -> {ART_DIR / 'model.joblib'}")
    print(f"Saved metrics -> {ART_DIR / 'metrics.json'}")


if __name__ == "__main__":
    main()