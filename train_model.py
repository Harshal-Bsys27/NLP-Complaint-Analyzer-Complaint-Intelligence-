from __future__ import annotations

import json
import os
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from src.preprocessing import preprocess_text

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
PLOTS_DIR = PROJECT_ROOT / "plots"

for directory in [DATA_DIR, MODELS_DIR, PLOTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)


def load_dataset(path: str | None = None) -> pd.DataFrame:
    candidates = [
        path,
        os.path.join("data", "complaints.csv"),
        DATA_DIR / "raw" / "complaints.csv",
        DATA_DIR / "processed" / "complaints.csv",
    ]

    for candidate in candidates:
        if not candidate:
            continue
        if isinstance(candidate, Path):
            if candidate.exists():
                return pd.read_csv(candidate)
        else:
            if os.path.exists(candidate):
                return pd.read_csv(candidate)

    raise FileNotFoundError(
        "Dataset not found. Place a complaints.csv file under data/ or data/raw/."
    )


def build_label_mapping(value: str) -> str:
    value = str(value or "").strip()
    mapping = {
        "credit reporting": "Credit reporting",
        "credit card": "Credit card",
        "mortgage": "Mortgage",
        "debt collection": "Debt collection",
        "student loan": "Student loan",
        "checking or savings account": "Checking or savings",
        "money transfer": "Money transfer",
        "consumer loan": "Consumer loan",
    }
    return mapping.get(value.lower(), value.title())


def prepare_data(df: pd.DataFrame) -> pd.DataFrame:
    required = {"Consumer complaint narrative", "Product"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset must contain columns: {sorted(required)}. Missing: {sorted(missing)}")

    cleaned = df[["Consumer complaint narrative", "Product"]].copy()
    cleaned = cleaned.dropna(subset=["Consumer complaint narrative", "Product"]).reset_index(drop=True)
    cleaned["Consumer complaint narrative"] = cleaned["Consumer complaint narrative"].astype(str)
    cleaned["Product"] = cleaned["Product"].map(build_label_mapping)
    cleaned["processed_text"] = cleaned["Consumer complaint narrative"].apply(preprocess_text)
    return cleaned


def train_and_evaluate():
    df = load_dataset()
    prepared = prepare_data(df)

    X = prepared["processed_text"]
    y = prepared["Product"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=2)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    model = LogisticRegression(max_iter=2000, class_weight="balanced")
    model.fit(X_train_vec, y_train)

    preds = model.predict(X_test_vec)

    metrics = {
        "accuracy": accuracy_score(y_test, preds),
        "precision": precision_score(y_test, preds, average="macro", zero_division=0),
        "recall": recall_score(y_test, preds, average="macro", zero_division=0),
        "f1": f1_score(y_test, preds, average="macro", zero_division=0),
        "classification_report": classification_report(y_test, preds, zero_division=0),
        "confusion_matrix": confusion_matrix(y_test, preds, labels=sorted(y.unique())),
    }

    MODEL_PATH = MODELS_DIR / "complaint_classifier.joblib"
    VECTOR_PATH = MODELS_DIR / "tfidf_vectorizer.joblib"
    joblib.dump(model, MODEL_PATH)
    joblib.dump(vectorizer, VECTOR_PATH)
    with open(MODELS_DIR / "evaluation_metrics.json", "w", encoding="utf-8") as metrics_file:
        json.dump(
            {
                "accuracy": metrics["accuracy"],
                "precision": metrics["precision"],
                "recall": metrics["recall"],
                "f1": metrics["f1"],
                "labels": sorted(y.unique().tolist()),
                "confusion_matrix": metrics["confusion_matrix"].tolist(),
            },
            metrics_file,
            indent=2,
        )

    print("Training complete.")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall: {metrics['recall']:.4f}")
    print(f"F1: {metrics['f1']:.4f}")
    print(metrics["classification_report"])

    return metrics, model, vectorizer


if __name__ == "__main__":
    train_and_evaluate()
