from __future__ import annotations

import json
from pathlib import Path

import joblib
import nltk
import pandas as pd
from nltk.corpus import twitter_samples
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

from src.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parent
MODELS_DIR = ROOT / "models"
MODELS_DIR.mkdir(exist_ok=True)


def load_sentiment_data():
    complaint_path = ROOT / "data" / "sentiment_complaints.csv"
    if complaint_path.exists():
        data = pd.read_csv(complaint_path)
        required = {"text", "sentiment"}
        if not required.issubset(data.columns):
            raise ValueError("data/sentiment_complaints.csv must contain text and sentiment columns.")
        data = data.dropna(subset=["text", "sentiment"])
        labels = data["sentiment"].astype(str).str.upper().str.strip()
        valid = labels.isin({"POSITIVE", "NEGATIVE", "NEUTRAL"})
        if valid.sum() < 20 or labels[valid].nunique() < 2:
            raise ValueError("The complaint sentiment CSV needs at least 20 valid rows and two sentiment labels.")
        return [preprocess_text(text) for text in data.loc[valid, "text"]], labels[valid].tolist()

    try:
        twitter_samples.strings("positive_tweets.json")
    except LookupError:
        nltk.download("twitter_samples", quiet=True)

    positive = twitter_samples.strings("positive_tweets.json")
    negative = twitter_samples.strings("negative_tweets.json")
    texts = positive + negative
    labels = ["POSITIVE"] * len(positive) + ["NEGATIVE"] * len(negative)
    processed = [preprocess_text(text) for text in texts]
    return processed, labels


def train_sentiment_model():
    texts, labels = load_sentiment_data()
    train_texts, test_texts, train_labels, test_labels = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )

    vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=2)
    train_vectors = vectorizer.fit_transform(train_texts)
    test_vectors = vectorizer.transform(test_texts)

    model = LogisticRegression(max_iter=1500, class_weight="balanced")
    model.fit(train_vectors, train_labels)
    predictions = model.predict(test_vectors)

    metrics = {
        "accuracy": accuracy_score(test_labels, predictions),
        "precision": precision_score(test_labels, predictions, average="macro", zero_division=0),
        "recall": recall_score(test_labels, predictions, average="macro", zero_division=0),
        "f1": f1_score(test_labels, predictions, average="macro", zero_division=0),
        "labels": sorted(set(labels)),
        "classification_report": classification_report(test_labels, predictions, zero_division=0),
        "dataset": "Complaint sentiment CSV" if (ROOT / "data" / "sentiment_complaints.csv").exists() else "NLTK Twitter Samples",
    }

    joblib.dump(model, MODELS_DIR / "sentiment_model.joblib")
    joblib.dump(vectorizer, MODELS_DIR / "sentiment_vectorizer.joblib")
    (MODELS_DIR / "sentiment_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print("Sentiment model training complete.")
    print(f"Accuracy: {metrics['accuracy']:.4f}")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall: {metrics['recall']:.4f}")
    print(f"F1: {metrics['f1']:.4f}")
    print(metrics["classification_report"])
    return metrics


if __name__ == "__main__":
    train_sentiment_model()
