from __future__ import annotations


CATEGORY_ACTIONS = {
    "credit reporting": "Review the disputed report entry and verify the supporting account records.",
    "debt collection": "Verify the debt balance, payment history, and collection contact records.",
    "mortgage": "Review the payment history, loan account, and applicable mortgage servicing records.",
}


def calculate_risk_score(priority: str, sentiment: dict, confidence: float) -> dict:
    """Combine transparent signals into a review-priority risk score."""
    priority_points = {"LOW": 20, "MEDIUM": 50, "HIGH": 80}
    sentiment_points = {"POSITIVE": 0, "NEUTRAL": 8, "NEGATIVE": 20}
    score = priority_points.get(str(priority).upper(), 20)
    score += sentiment_points.get(str(sentiment.get("label", "")).upper(), 8)
    score += round(max(0.0, 1.0 - float(confidence or 0.0)) * 10)
    score = min(score, 100)
    level = "HIGH" if score >= 70 else "MEDIUM" if score >= 40 else "LOW"
    return {"score": score, "level": level}


def recommend_resolution(category: str, priority: str, sentiment: dict) -> dict:
    """Return a concise, human-reviewable action recommendation."""
    normalized_category = str(category or "").lower()
    action = next(
        (value for key, value in CATEGORY_ACTIONS.items() if key in normalized_category),
        "Review the complaint details and route it to the most appropriate support team.",
    )
    if str(priority).upper() == "HIGH":
        action = f"Escalate for priority review. {action}"
    elif str(sentiment.get("label", "")).upper() == "NEGATIVE":
        action = f"Respond with empathy and confirm the next step. {action}"
    return {"action": action, "reason": f"Based on {category} classification and {priority} priority."}
