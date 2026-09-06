from __future__ import annotations

import os
from pathlib import Path

import joblib
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models"


def load_model_bundle():
    model_path = MODEL_DIR / "complaint_classifier.joblib"
    vectorizer_path = MODEL_DIR / "tfidf_vectorizer.joblib"

    if not model_path.exists() or not vectorizer_path.exists():
        raise FileNotFoundError(
            "Trained model files are missing. Run train_model.py before starting the app."
        )

    model = joblib.load(model_path)
    vectorizer = joblib.load(vectorizer_path)
    return model, vectorizer


def predict_category(text: str):
    from src.preprocessing import preprocess_text

    if not text or not str(text).strip():
        raise ValueError("Complaint text cannot be empty.")

    model, vectorizer = load_model_bundle()
    prepared = preprocess_text(text)
    transformed = vectorizer.transform([prepared])
    prediction = model.predict(transformed)[0]
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(transformed)[0]
        confidence = float(max(probabilities))
    else:
        scores = model.decision_function(transformed)
        if scores.ndim == 1:
            confidence = float(1 / (1 + np.exp(-abs(scores[0]))))
        else:
            sorted_scores = np.sort(scores[0])
            margin = float(sorted_scores[-1] - sorted_scores[-2])
            confidence = float(1 / (1 + np.exp(-margin)))
    return prediction, confidence
