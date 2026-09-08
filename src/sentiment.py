from pathlib import Path

import joblib

from src.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parents[1]

NEGATIVE_WORDS = {
    "refund",
    "charged",
    "fraud",
    "error",
    "late",
    "delay",
    "blocked",
    "unable",
    "wrong",
    "issue",
    "angry",
    "fail",
    "loss",
    "unauthorized",
    "dispute",
    "bankrupt",
    "debt",
    "service",
    "never",
    "not",
    "cancel",
    "scam",
    "harass",
    "missing",
    "deny",
    "damage",
    "poor",
}

POSITIVE_WORDS = {
    "thanks",
    "resolved",
    "fixed",
    "helpful",
    "happy",
    "good",
    "great",
    "resolved",
    "thanks",
    "supportive",
    "quick",
    "improved",
    "clear",
    "positive",
    "satisfied",
}


def analyze_sentiment(text: str) -> dict:
    """Return a lightweight sentiment label for the complaint text."""
    cleaned = preprocess_text(text)
    tokens = cleaned.split()

    pos_hits = [token for token in tokens if token in POSITIVE_WORDS]
    neg_hits = [token for token in tokens if token in NEGATIVE_WORDS]

    model_path = ROOT / "models" / "sentiment_model.joblib"
    vectorizer_path = ROOT / "models" / "sentiment_vectorizer.joblib"
    model_used = False
    confidence = None

    if model_path.exists() and vectorizer_path.exists() and cleaned:
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        transformed = vectorizer.transform([cleaned])
        label = str(model.predict(transformed)[0])
        if hasattr(model, "predict_proba"):
            confidence = float(max(model.predict_proba(transformed)[0]))
        model_used = True
    else:
        score = len(pos_hits) - len(neg_hits)
        if score > 0:
            label = "POSITIVE"
        elif score < 0:
            label = "NEGATIVE"
        else:
            label = "NEUTRAL"

    return {
        "label": label,
        "score": len(pos_hits) - len(neg_hits),
        "positive_terms": pos_hits,
        "negative_terms": neg_hits,
        "confidence": confidence,
        "model_used": model_used,
    }
