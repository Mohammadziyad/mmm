# Week 05 Evaluation Report — Issue-Category Classifier (DevInsight AI Lite)

- **Repository:** `https://github.com/Mohammadziyad/mmm`
- **Collaborators:** `Mohammadziyad`, `GhostReaperXX` (Pending Invite)
- **Random Seed:** `42`
- **Artifacts:** `artifacts/week-05/model.joblib`, `artifacts/week-05/metrics.json`
- **Label Rules & Source:** `ml/labels.md` (Synthetic / fictional software issue examples; no PII, credentials, or private data)

## 1. Environment & Package Versions

- `pandas==3.1.2`
- `scikit-learn==1.10.0`
- `joblib==1.6.0`
- `numpy==2.5.5`
- `scipy==1.18.1`

## 2. Reproducible Run Instructions

```cmd
cd /d "C:\Users\nopie\Desktop\week quest 3\mmm"
.venv\Scripts\python.exe ml\prepare_data.py
.venv\Scripts\python.exe ml\train_eval.py


3. Dataset Summary & Split Hygiene

Total rows: 40 (balanced across 4 classes: ui=10, auth=10, backend=10, docs=10)

Missing values: 0 (group_id, text, label)

Exact duplicate texts: 0

Split strategy: GroupShuffleSplit (group_id) applied before fitting TfidfVectorizer so duplicate/near-identical reports never leak across splits.

Partition sizes: train=23, dev=9, test=84.

Run 1 Evaluation Results (Baseline vs. TF-IDF + Logistic Regression)

Model:        DummyClassifier     DummyClassifier        TF-IDF +               TF-IDF + 
              (most_frequent)     (most_frequent)        LogisticRegression     LogisticRegression


Split         DEV (n=9)           TEST (n=8)             DEV (n=9)              TEST (n=8)

Accuracy      0.2222              0.0000                 0.2222                 0.0000

Macro-F       10.0909             0.0000                 0.0909                 0.0000

Weighted-F1   0.0808              0.0000                 0.0808                 0.0000

Notes         Predicts auth       auth has support=0     Matches baseline;      7 predicted auth,
              for all rows        in TEST                predicts auth          1 predicted backend


 TEST Confusion Matrix (labels = ['auth', 'backend', 'docs', 'ui'])
 [[0, 0, 0, 0], [3, 0, 0, 0], [2, 0, 0, 0], [2, 1, 0, 0]]
 
 5. Error Analysis (TEST Set)
 
 All 8 held-out test samples were misclassified in Run 1:
 true=ui | pred=auth — Static CSS fails to load with NotSameOrigin
 true=ui | pred=auth — Modal backdrop stays visible after closing
 true=ui | pred=backend — Dark mode contrast too low on badges
 true=backend | pred=auth — POST /issues returns 500 on malformed payload
 true=backend | pred=auth — PATCH /issues ignores status validation error
 true=backend | pred=auth — Uvicorn worker leaks memory after retries
 true=docs | pred=auth — API docs example payload uses old field name
 true=docs | pred=auth — Changelog missing status enum values
 
 Why This Happened

 Very small training set (train=23): With 4 classes and (1, 2) n-grams, TF-IDF features are too sparse for LogisticRegression to learn stable decision boundaries.
 
 Unstratified group split: GroupShuffleSplit on only 40 rows placed zero auth samples into TEST (support=0) while leaving auth dominant in TRAIN, causing the classifier to collapse toward auth just like the majority-class baseline.
 
 6. Limitations & Next Steps
 
 Expand the synthetic dataset to 80–100 diverse, de-identified examples (20–25 per class) while keeping near-duplicates grouped under group_id.
 Verify class presence across train, dev, and test before fitting (e.g., stratified group split).
 Re-run train_eval.py and compare class_weight="balanced" using DEV only—never tune on TEST.