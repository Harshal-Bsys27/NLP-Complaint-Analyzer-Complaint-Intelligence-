from src.preprocessing import preprocess_text

HIGH_PRIORITY_KEYWORDS = {
    "blocked",
    "unauthorized",
    "fraud",
    "security",
    "charged",
    "duplicate",
    "urgent",
    "breach",
    "hack",
    "lost",
    "account",
    "debt",
    "payment",
    "refund",
    "money",
    "illegal",
}

MEDIUM_PRIORITY_KEYWORDS = {
    "delay",
    "late",
    "error",
    "issue",
    "wrong",
    "slow",
    "missing",
    "problem",
    "unable",
    "cancel",
    "service",
}


def get_priority_indicators(text: str):
    """Return the urgency-related terms that triggered the priority decision."""
    cleaned = preprocess_text(text)
    tokens = set(cleaned.split())
    high_hits = sorted(tokens.intersection(HIGH_PRIORITY_KEYWORDS))
    if high_hits:
        return high_hits, "HIGH"

    medium_hits = sorted(tokens.intersection(MEDIUM_PRIORITY_KEYWORDS))
    if medium_hits:
        return medium_hits, "MEDIUM"

    return [], "LOW"


def estimate_priority(text: str) -> str:
    """Estimate complaint priority using a transparent rule-based NLP approach."""
    _, priority = get_priority_indicators(text)
    return priority
