from __future__ import annotations

import json
import tempfile
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any

import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.classifier import get_category_terms, predict_category
from src.department import recommend_department
from src.insights import calculate_risk_score, recommend_resolution
from src.preprocessing import extract_keywords, preprocess_text
from src.priority import estimate_priority, get_priority_indicators
from src.sentiment import analyze_sentiment
from train_model import MODELS_DIR, prepare_data
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
import joblib

ROOT = Path(__file__).resolve().parents[1]

app = FastAPI(title="Complaint Intelligence API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "https://complaint-intelligence-frontend.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ComplaintRequest(BaseModel):
    text: str = Field(min_length=5, max_length=5000)


class FeedbackRequest(BaseModel):
    complaint_text: str = Field(min_length=5, max_length=5000)
    predicted_category: str
    corrected_category: str | None = None
    predicted_priority: str
    corrected_priority: str | None = None
    helpful: bool


class CaseCreateRequest(BaseModel):
    complaint_text: str = Field(min_length=5, max_length=5000)
    category: str
    sentiment: str
    priority: str
    department: str
    risk_score: int = Field(ge=0, le=100)
    risk_level: str
    recommendation: str


class CaseStatusRequest(BaseModel):
    case_id: str
    status: str
    note: str = ""


CASES_PATH = ROOT / "data" / "cases.jsonl"
VALID_CASE_STATUSES = {"New", "Under Review", "Resolved", "Closed"}


def load_cases() -> list[dict[str, Any]]:
    if not CASES_PATH.exists():
        return []
    cases: list[dict[str, Any]] = []
    with CASES_PATH.open("r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                cases.append(json.loads(line))
    return cases


def save_cases(cases: list[dict[str, Any]]) -> None:
    CASES_PATH.parent.mkdir(exist_ok=True)
    with CASES_PATH.open("w", encoding="utf-8") as file:
        for case in cases:
            file.write(json.dumps(case) + "\n")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@lru_cache(maxsize=1)
def load_dashboard_data() -> pd.DataFrame:
    dataset_path = ROOT / "data" / "complaints.csv"
    if not dataset_path.exists():
        return pd.DataFrame(columns=["complaint", "category"])
    return (
        pd.read_csv(dataset_path, usecols=["Consumer complaint narrative", "Product"])
        .dropna()
        .rename(columns={"Consumer complaint narrative": "complaint", "Product": "category"})
    )


def model_ready() -> bool:
    return all(
        (ROOT / "models" / name).exists()
        for name in ["complaint_classifier.joblib", "tfidf_vectorizer.joblib"]
    )


@app.get("/api/health")
def health() -> dict[str, Any]:
    sentiment_ready = all(
        (ROOT / "models" / name).exists()
        for name in ["sentiment_model.joblib", "sentiment_vectorizer.joblib"]
    )
    return {"status": "ok", "model_ready": model_ready(), "sentiment_ready": sentiment_ready}


@app.post("/api/analyze")
def analyze(request: ComplaintRequest) -> dict[str, Any]:
    text = request.text.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Complaint text cannot be empty.")

    processed = preprocess_text(text)
    sentiment = analyze_sentiment(text)
    priority_terms, priority = get_priority_indicators(text)
    category = "Unavailable"
    confidence = 0.0
    status = "model_unavailable"

    if model_ready():
        try:
            category, confidence = predict_category(text)
            status = "trained_model"
        except Exception as error:
            raise HTTPException(status_code=503, detail=f"Model inference failed: {error}") from error

    return {
        "category": category,
        "confidence": confidence,
        "sentiment": sentiment,
        "priority": priority,
        "priority_terms": priority_terms,
        "department": recommend_department(category),
        "processed_text": processed,
        "keywords": extract_keywords(text),
        "category_terms": get_category_terms(category),
        "model_status": status,
        "risk": calculate_risk_score(priority, sentiment, confidence),
        "recommendation": recommend_resolution(category, priority, sentiment),
    }


@app.post("/api/feedback")
def feedback(request: FeedbackRequest) -> dict[str, str]:
    """Store human review feedback as JSONL for future model improvement."""
    feedback_path = ROOT / "data" / "feedback.jsonl"
    feedback_path.parent.mkdir(exist_ok=True)
    with feedback_path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(request.model_dump()) + "\n")
    return {"status": "recorded"}


@app.post("/api/cases")
def create_case(request: CaseCreateRequest) -> dict[str, Any]:
    cases = load_cases()
    next_number = max([int(case["case_id"].replace("CI-", "")) for case in cases if str(case.get("case_id", "")).startswith("CI-") and str(case["case_id"]).replace("CI-", "").isdigit()] or [1000]) + 1
    timestamp = utc_now()
    case = {
        "case_id": f"CI-{next_number}",
        "status": "New",
        "created_at": timestamp,
        "updated_at": timestamp,
        "history": [{"status": "New", "note": "Case created from analyzer", "at": timestamp}],
        **request.model_dump(),
    }
    with CASES_PATH.open("a", encoding="utf-8") as file:
        file.write(json.dumps(case) + "\n")
    return case


@app.get("/api/cases")
def list_cases(status: str | None = None, search: str | None = None) -> dict[str, Any]:
    cases = load_cases()
    if status:
        cases = [case for case in cases if case.get("status") == status]
    if search:
        needle = search.lower()
        cases = [case for case in cases if needle in json.dumps(case).lower()]
    cases.reverse()
    return {"total": len(cases), "cases": cases}


@app.patch("/api/cases/status")
def update_case_status(request: CaseStatusRequest) -> dict[str, Any]:
    if request.status not in VALID_CASE_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid case status.")
    cases = load_cases()
    timestamp = utc_now()
    for case in cases:
        if case.get("case_id") == request.case_id:
            case["status"] = request.status
            case["updated_at"] = timestamp
            case.setdefault("history", []).append({"status": request.status, "note": request.note.strip(), "at": timestamp})
            save_cases(cases)
            return case
    raise HTTPException(status_code=404, detail="Case not found.")


@app.get("/api/dashboard")
def dashboard(category: str | None = None, search: str | None = None) -> dict[str, Any]:
    metrics_path = ROOT / "models" / "evaluation_metrics.json"
    comparison_path = ROOT / "models" / "model_comparison.json"
    metrics = json.loads(metrics_path.read_text(encoding="utf-8")) if metrics_path.exists() else None
    comparison = json.loads(comparison_path.read_text(encoding="utf-8")) if comparison_path.exists() else []
    overview = {"total": 0, "categories": [], "sentiment": [], "priority": [], "records": []}
    data = load_dashboard_data().copy()
    if not data.empty:
        if category:
            data = data[data["category"].astype(str) == category]
        if search:
            data = data[data["complaint"].astype(str).str.contains(search, case=False, regex=False, na=False)]
        text = data["complaint"].astype(str).str.lower()
        negative = text.str.contains(r"refund|charged|fraud|error|late|delay|blocked|wrong|issue|angry|unauthorized|dispute|debt|never|missing|deny|poor", regex=True, na=False)
        positive = text.str.contains(r"thanks|resolved|fixed|helpful|happy|good|great|supportive|quick|improved|satisfied", regex=True, na=False)
        high = text.str.contains(r"blocked|unauthorized|fraud|security|charged|duplicate|urgent|breach|hack|lost|payment|refund|money|illegal", regex=True, na=False)
        medium = text.str.contains(r"delay|late|error|issue|wrong|slow|missing|problem|unable|cancel|service", regex=True, na=False)
        data["sentiment"] = "NEUTRAL"
        data.loc[negative & ~positive, "sentiment"] = "NEGATIVE"
        data.loc[positive & ~negative, "sentiment"] = "POSITIVE"
        data["priority"] = "LOW"
        data.loc[medium, "priority"] = "MEDIUM"
        data.loc[high, "priority"] = "HIGH"
        overview = {
            "total": len(data),
            "categories": [{"name": str(name), "value": int(value)} for name, value in data["category"].value_counts().items()],
            "sentiment": [{"name": str(name), "value": int(value)} for name, value in data["sentiment"].value_counts().items()],
            "priority": [{"name": str(name), "value": int(value)} for name, value in data["priority"].value_counts().items()],
            "records": data[["category", "sentiment", "priority", "complaint"]].head(100).to_dict(orient="records"),
        }
    return {"model_ready": model_ready(), "evaluation": metrics, "comparison": comparison, "overview": overview}


@app.post("/api/retrain")
async def retrain(file: UploadFile = File(...)) -> dict[str, Any]:
    """Validate and retrain the category model from an uploaded CSV."""
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Upload a CSV file.")

    content = await file.read()
    if len(content) > 150 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Dataset must be smaller than 150 MB.")

    with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as temporary_file:
        temporary_file.write(content)
        temporary_path = temporary_file.name

    try:
        prepared = prepare_data(pd.read_csv(temporary_path))
        if prepared["Product"].nunique() < 2 or len(prepared) < 20:
            raise ValueError("Dataset needs at least 20 rows and two categories.")
        train_texts, test_texts, train_labels, test_labels = train_test_split(
            prepared["processed_text"], prepared["Product"], test_size=0.25, random_state=42, stratify=prepared["Product"]
        )
        vectorizer = TfidfVectorizer(max_features=10000, ngram_range=(1, 2), min_df=2)
        train_vectors = vectorizer.fit_transform(train_texts)
        test_vectors = vectorizer.transform(test_texts)
        model = LinearSVC(dual="auto", class_weight="balanced", max_iter=5000)
        model.fit(train_vectors, train_labels)
        predictions = model.predict(test_vectors)
        metrics = {
            "accuracy": accuracy_score(test_labels, predictions),
            "precision": precision_score(test_labels, predictions, average="macro", zero_division=0),
            "recall": recall_score(test_labels, predictions, average="macro", zero_division=0),
            "f1": f1_score(test_labels, predictions, average="macro", zero_division=0),
            "labels": sorted(prepared["Product"].unique().tolist()),
            "confusion_matrix": confusion_matrix(test_labels, predictions, labels=sorted(prepared["Product"].unique())).tolist(),
        }
        joblib.dump(model, MODELS_DIR / "complaint_classifier.joblib")
        joblib.dump(vectorizer, MODELS_DIR / "tfidf_vectorizer.joblib")
        (MODELS_DIR / "evaluation_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
        return {"status": "trained", "rows": len(prepared), "metrics": metrics}
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    finally:
        Path(temporary_path).unlink(missing_ok=True)
