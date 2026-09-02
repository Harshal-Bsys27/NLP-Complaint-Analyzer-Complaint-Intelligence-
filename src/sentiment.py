from src.preprocessing import preprocess_text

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

    score = len(pos_hits) - len(neg_hits)

    if score > 0:
        label = "POSITIVE"
    elif score < 0:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"

    return {
        "label": label,
        "score": score,
        "positive_terms": pos_hits,
        "negative_terms": neg_hits,
    }
