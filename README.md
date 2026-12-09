# Complaint Intelligence

**An explainable NLP workspace for customer complaint triage.**

Complaint Intelligence classifies complaint narratives, estimates sentiment and urgency, suggests a support team and next action, and presents results through a React dashboard connected to a FastAPI backend. The project combines classical machine learning with transparent rules so its outputs can be inspected and explained.

> This repository is an academic and demonstration project. Its predictions and risk indicators support review; they are not a substitute for a trained human decision-maker.

## Contents

- [What it does](#what-it-does)
- [Application screenshots](#application-screenshots)
- [System architecture](#system-architecture)
- [Complaint analysis flow](#complaint-analysis-flow)
- [Models and evaluation](#models-and-evaluation)
- [Data](#data)
- [Run locally](#run-locally)
- [Train models](#train-models)
- [API reference](#api-reference)
- [Tests](#tests)
- [Repository map](#repository-map)
- [Deployment](#deployment)
- [Limitations and privacy](#limitations-and-privacy)
- [Project documents](#project-documents)

## What it does

Given complaint text, the application returns a category prediction, sentiment signals, a rule-based priority, a department suggestion, category evidence, a risk score, and a recommended next action.

| Capability | Implementation |
|---|---|
| Category prediction | TF-IDF features with a Linear Support Vector Classifier |
| Sentiment | TF-IDF + Logistic Regression artifacts when available; keyword fallback otherwise |
| Priority | Transparent HIGH / MEDIUM / LOW keyword rules |
| Department routing | Category-to-department mapping |
| Risk and next action | Explainable rules using priority, sentiment, and category-model confidence |
| Dashboard | Complaint summaries, model comparison, evaluation charts, and confusion matrix |
| Human review | Feedback captured locally as JSON Lines for later review |
| Complaint tracking | Create cases, update status, and retain a local resolution history |
| Interface | React + Vite dashboard connected to FastAPI |

Text preprocessing lowercases and normalizes text, removes URLs, punctuation and stop words, drops short/redaction tokens, and lemmatizes the remaining terms. Training and inference use the same preprocessing function.

## Application screenshots

The screenshots below show the main analyzer workflow and the model analytics available in the React + FastAPI application.

### 1. Analyzer workspace

<p align="center">
  <img src="docs/screenshots/Homepage.png" alt="Complaint Intelligence analyzer workspace with sample complaint controls and analysis form" width="1100">
</p>
<p align="center"><em>Figure 1. Analyzer workspace for entering or selecting a customer complaint.</em></p>

### 2. Complaint analysis result

<p align="center">
  <img src="docs/screenshots/Analyze_Result.png" alt="Complaint analysis result showing category, sentiment, priority, department, evidence, risk, and recommendation" width="1100">
</p>
<p align="center"><em>Figure 2. Analysis output with predicted category, sentiment, priority, department, evidence terms, risk score, and recommended action.</em></p>

### 3. Analytics dashboard

<p align="center">
  <img src="docs/screenshots/anayltics_section.png" alt="Analytics dashboard showing dataset summary metrics, category distribution, sentiment mix, and priority mix" width="1100">
</p>
<p align="center"><em>Figure 3. Dataset overview with complaint totals, filters, and category, sentiment, and priority summaries.</em></p>

### 4. Model evaluation

<p align="center">
  <img src="docs/screenshots/model_evaluation.png" alt="Model evaluation dashboard with model comparison charts, scores, and confusion matrix" width="1100">
</p>
<p align="center"><em>Figure 4. Saved model comparison, evaluation profile, and confusion matrix for the held-out test set.</em></p>

## System architecture

The React application calls FastAPI for analysis and dashboard data. FastAPI calls the shared Python NLP modules and loads the saved model artifacts. Training scripts create the artifacts consumed by inference.

```mermaid
flowchart LR
  User[Analyst or reviewer]

  React[React and Vite dashboard]

  subgraph Service[FastAPI service]
    Routes[Health, analyze, dashboard, feedback, retrain]
  end

  subgraph Logic[Shared Python modules]
    Prep[Text preprocessing]
    Classifier[TF-IDF and Linear SVM]
    Sentiment[Sentiment model or keyword fallback]
    Rules[Priority, department, risk, recommendations]
  end

  subgraph Files[Local data and artifacts]
    Models[(Saved models and evaluation JSON)]
    Complaints[(CFPB complaint CSV)]
    Feedback[(feedback.jsonl)]
  end

  User --> React
  React -->|HTTP / JSON| Routes
  Routes --> Prep
  Routes --> Classifier
  Routes --> Sentiment
  Routes --> Rules
  Classifier --> Models
  Sentiment --> Models
  Routes --> Complaints
  Routes --> Feedback
  Trainer[train_model.py and train_sentiment.py] --> Models
  Complaints --> Trainer
```

## Complaint analysis flow

```mermaid
flowchart TD
  A[Complaint submitted] --> B{Text is 5 to 5000 characters?}
  B -- No --> E[Return validation error]
  B -- Yes --> C[Normalize, remove stop words, lemmatize]
  C --> D{Category model artifacts available?}
  D -- Yes --> F[TF-IDF transform and Linear SVM prediction]
  D -- No --> G[Category unavailable; report model status]
  C --> H{Sentiment artifacts available?}
  H -- Yes --> I[Sentiment model prediction]
  H -- No --> J[Keyword-based sentiment fallback]
  C --> K[Priority keyword rules]
  F --> L[Department mapping]
  G --> L
  I --> M[Risk score and recommended action]
  J --> M
  K --> M
  L --> M
  M --> N[Return labels, evidence, and recommendations]
  N --> O[Optional human feedback]
```

The dashboard's historical sentiment and priority summaries use lightweight keyword scans across the local CSV. They are not produced by running full model inference for every historical row.

## Models and evaluation

The following are the currently saved evaluation results in `models/`. They reflect the dataset and split used for those training runs; retraining can change them.

### Category model

The selected classifier is `LinearSVC` with balanced class weights. The training workflow uses a stratified 75/25 train/test split (`random_state=42`) and TF-IDF with up to 10,000 features, unigrams and bigrams, and `min_df=2`.

| Model | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| Linear SVM | 96.32% | 92.39% | 94.25% | 93.29% |
| Logistic Regression | 94.08% | 86.76% | 94.73% | 90.09% |
| Naive Bayes | 89.55% | 79.61% | 89.15% | 83.55% |

The current saved category labels are Credit Reporting Or Other Personal Consumer Reports, Debt collection, and Mortgage. The comparison artifacts are stored in `models/model_comparison.json`.

### Sentiment baseline

The saved sentiment model currently uses the NLTK Twitter Samples corpus, not complaint-specific sentiment labels.

| Dataset | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| NLTK Twitter Samples | 75.00% | 75.10% | 75.00% | 74.97% |

Treat sentiment as a baseline signal. For a stronger complaint-domain model, prepare reviewed labels using the supplied template and retrain the sentiment classifier.

## Data

Category training expects a CSV at `data/complaints.csv` with these columns:

| Column | Use |
|---|---|
| `Consumer complaint narrative` | Complaint text |
| `Product` | Category label |

The data source is the [Consumer Financial Protection Bureau Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/). The dataset may not be included in every clone or deployment; obtain it from the source and keep it in the expected local path. Avoid committing private, restricted, or unnecessarily large data.

An optional complaint-specific sentiment CSV can be created from `data/sentiment_complaints_template.csv`. It must contain `text` and `sentiment` columns, with labels `POSITIVE`, `NEGATIVE`, or `NEUTRAL`.

## Run locally

### Prerequisites

- Python 3.10–3.12 recommended
- Node.js and npm for the React dashboard
- The complaint CSV and saved model artifacts for full local analytics and category inference

### 1. Install Python dependencies

From the repository root, create and activate a virtual environment.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, allow scripts for the current terminal session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

NLTK downloads the preprocessing resources as needed. The sentiment training script downloads `twitter_samples` if the optional complaint-specific CSV is not present.

### 2. Install frontend dependencies

```powershell
cd frontend
npm install
cd ..
```

The frontend defaults to `http://localhost:8000`. For a different API URL, copy `frontend/.env.example` to `frontend/.env`, set `VITE_API_URL`, and restart Vite.

### 3. Start React + FastAPI

Use two terminals, both with the repository's Python environment activated where needed.

**Terminal A: API, from the repository root**

```powershell
python -m uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal B: frontend**

```powershell
cd frontend
npm run dev
```

Open the Vite URL printed in the terminal, usually `http://localhost:5173`. API health is available at `http://127.0.0.1:8000/api/health`; interactive API docs are at `http://127.0.0.1:8000/docs`.

For a step-by-step startup checklist, see [STARTUP_GUIDE.md](STARTUP_GUIDE.md).

## Train models

Run training commands from the repository root with the Python environment active.

### Category classifier

```bash
python train_model.py
```

Reads `data/complaints.csv`, validates the required columns, preprocesses narratives, trains and evaluates LinearSVC, and writes the model, vectorizer, and metrics under `models/`.

### Compare category models

```bash
python evaluate_models.py
```

Compares the supported classical baselines and writes the comparison metrics used by the dashboard.

### Sentiment classifier

```bash
python train_sentiment.py
```

Uses `data/sentiment_complaints.csv` when present; otherwise it uses NLTK Twitter Samples. It saves sentiment model, vectorizer, and metric artifacts under `models/`.

### Training workflow

```mermaid
flowchart LR
  CSV[Complaint CSV] --> Schema[Validate narrative and product columns]
  Schema --> Clean[Shared text preprocessing]
  Clean --> Split[Stratified train/test split]
  Split --> TFIDF[Fit TF-IDF features]
  TFIDF --> SVM[Train Linear SVM]
  SVM --> Evaluate[Evaluate accuracy, macro precision, recall, F1]
  Evaluate --> Artifacts[Save model, vectorizer, metrics, confusion matrix]
  Artifacts --> App[FastAPI inference service]
```

## API reference

Base URL for local development: `http://127.0.0.1:8000`.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/health` | API status and category/sentiment model readiness |
| `POST` | `/api/analyze` | Analyze one complaint (text length: 5–5000 characters) |
| `GET` | `/api/dashboard` | Evaluation, model comparison, and complaint summaries |
| `POST` | `/api/feedback` | Append a human review record to local JSONL |
| `POST` | `/api/retrain` | Validate an uploaded CSV and retrain the category model |
| `POST` | `/api/cases` | Create a tracked complaint case from an analysis result |
| `GET` | `/api/cases` | List cases with optional status and text filters |
| `PATCH` | `/api/cases/status` | Update a case status and append to its history |

### Analyze a complaint

```http
POST /api/analyze
Content-Type: application/json
```

```json
{
  "text": "My credit report contains incorrect information and the dispute was not resolved."
}
```

The response includes `category`, category `confidence`, a `sentiment` object, `priority` and triggering terms, `department`, preprocessed text and keywords, category evidence terms, `model_status`, `risk`, and `recommendation`. Category confidence is a model score, not a calibrated probability.

### Dashboard filters

`GET /api/dashboard` accepts optional `category` and `search` query parameters. It returns saved evaluation and model comparison data plus an overview derived from the local complaint CSV.

### Feedback and retraining

The feedback request records complaint text, predicted category/priority, optional corrections, and a `helpful` boolean. Feedback is appended to `data/feedback.jsonl`, which is intentionally excluded from version control.

Retraining accepts a multipart CSV upload using the form field `file`. The dataset must contain `Consumer complaint narrative` and `Product`, have at least 20 usable rows and two categories, and be smaller than 150 MB. A successful retrain replaces the saved category model, vectorizer, and evaluation metrics; keep backups if you need to preserve current artifacts.

## Tests

Run the test suite from the repository root:

```powershell
python -m pytest -q
```

The focused NLP pipeline tests can also be run with:

```powershell
python -m pytest -q tests\test_pipeline.py
```

Build the frontend production bundle with:

```powershell
cd frontend
npm run build
```

## Repository map

```text
NLP_Complaint_Analyzer/
├── api/main.py                  # FastAPI endpoints
├── data/                        # Local complaint data and templates
├── docs/                        # Architecture, deployment, viva, and report docs
├── frontend/                    # React + Vite dashboard
│   └── src/
│       ├── main.jsx              # Application views and interactions
│       ├── styles.css            # Base component styles
│       ├── themes.css            # Theme toggle styles
│       ├── palette.css           # Light/dark design tokens and colors
│       └── readability.css       # Responsive typography and layout
├── models/                      # Saved classifiers, vectorizers, metrics
├── notebooks/                   # Original NLP exploration notebook
├── plots/                       # Generated evaluation plots
├── src/                         # Shared preprocessing and inference logic
├── tests/                       # Pipeline tests
├── evaluate_models.py           # Compare category models
├── train_model.py               # Train category classifier
├── train_sentiment.py           # Train sentiment classifier
├── STARTUP_GUIDE.md             # Local startup instructions
└── requirements.txt             # Python dependencies
```

## Deployment

The repository includes `render.yaml` for a separate Python API service and static React frontend. See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for the deployment steps and environment configuration. The frontend's `VITE_API_URL` must point to the deployed API.

Before exposing the API publicly, add authentication, rate limiting, privacy controls, and production logging. The current project is intended for local demonstration and academic use.

## Limitations and privacy

- Sentiment is trained on general Twitter text unless complaint-specific labels are supplied; domain performance should be evaluated before relying on it.
- Priority, historical dashboard sentiment, department routing, and risk scoring are rule-based heuristics.
- The risk score is an operational indicator, not a validated financial, legal, or customer-harm assessment.
- Category results depend on the training data and label quality. The returned confidence score is not probability-calibrated.
- The API has no authentication or rate limiting by default. Do not send sensitive real-customer complaints to a public deployment.
- The dataset, feedback, and case records can contain sensitive information. Keep them local or use an approved secure storage process.

## Project documents

- [Startup guide](STARTUP_GUIDE.md)
- [Updated Experiment 10 PowerPoint deck (8 slides)](docs/EXP10_COMPLAINT_INTELLIGENCE_UPDATED.pptx)
- [PowerPoint deck generator](docs/build_exp10_presentation.py)
- [Project presentation script and viva notes](docs/PROJECT_PRESENTATION_SCRIPT.md)
- [Master project guide](docs/MASTER_PROJECT_GUIDE.md)
- [Deployment guide](docs/DEPLOYMENT.md)
- [Project explanation](docs/PROJECT_EXPLANATION.md)
- [Mini-project report](docs/MINI_PROJECT_REPORT.md)
- [Original notebook](notebooks/customer-complaint-NLP-text-classification.ipynb)

## Data source

Complaint narratives and product labels are based on the [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/). See `data/dataURL.txt` for the dataset source reference.

## License

See [LICENSE](LICENSE).
