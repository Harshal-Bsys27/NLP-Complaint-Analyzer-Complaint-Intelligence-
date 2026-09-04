from src.preprocessing import preprocess_text
from src.priority import estimate_priority
from src.department import recommend_department
from src.sentiment import analyze_sentiment


def test_preprocess_text_removes_punctuation_and_lowercases():
    text = "I was CHARGED twice!!! for my ORDER."
    result = preprocess_text(text)
    assert "charged" in result.lower()
    assert "order" in result.lower()
    assert "!" not in result


def test_priority_detection_high_for_urgent_issues():
    text = "My account was blocked and there is an unauthorized transaction."
    assert estimate_priority(text) == "HIGH"


def test_department_mapping_for_billing():
    assert recommend_department("Billing / Payment") == "Billing & Payments"


def test_department_mapping_matches_trained_categories():
    assert recommend_department("Debt collection") == "Debt Resolution Team"
    assert recommend_department("Mortgage") == "Mortgage Support"
    assert recommend_department("Credit reporting") == "Credit & Reporting Support"


def test_sentiment_for_negative_text():
    score = analyze_sentiment("I am very angry because my refund was never processed")
    assert score["label"] == "NEGATIVE"
