from __future__ import annotations

import json
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC

from train_model import MODELS_DIR, load_dataset, prepare_data


def evaluate_models():
    prepared = prepare_data(load_dataset())
    X_train, X_test, y_train, y_test = train_test_split(
        prepared["processed_text"],
        prepared["Product"],
        test_size=0.25,
        random_state=42,
        stratify=prepared["Product"],
    )

    vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=2)
    X_train_vectorized = vectorizer.fit_transform(X_train)
    X_test_vectorized = vectorizer.transform(X_test)

    candidates = {
        "Logistic Regression": LogisticRegression(max_iter=2000, class_weight="balanced"),
        "Linear SVM": LinearSVC(dual="auto", class_weight="balanced", max_iter=5000),
        "Naive Bayes": MultinomialNB(),
    }
    results = []

    for name, model in candidates.items():
        model.fit(X_train_vectorized, y_train)
        predictions = model.predict(X_test_vectorized)
        results.append(
            {
                "model": name,
                "accuracy": accuracy_score(y_test, predictions),
                "precision": precision_score(y_test, predictions, average="macro", zero_division=0),
                "recall": recall_score(y_test, predictions, average="macro", zero_division=0),
                "f1": f1_score(y_test, predictions, average="macro", zero_division=0),
            }
        )

    results.sort(key=lambda item: item["f1"], reverse=True)
    output_path = MODELS_DIR / "model_comparison.json"
    output_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    print("Model comparison complete.")
    for result in results:
        print(
            f"{result['model']}: accuracy={result['accuracy']:.4f}, "
            f"precision={result['precision']:.4f}, recall={result['recall']:.4f}, "
            f"f1={result['f1']:.4f}"
        )
    print(f"Saved results to {output_path}")
    return results


if __name__ == "__main__":
    evaluate_models()
