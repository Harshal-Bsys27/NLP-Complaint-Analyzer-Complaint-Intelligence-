# Complaint Intelligence: Master Project Guide

**Project:** NLP-Based Intelligent Customer Complaint Classification and Sentiment Analysis System  
**Product name:** Complaint Intelligence  
**Project type:** Academic NLP mini-project with a deployable React + FastAPI interface  
**Last verified:** 2026-09-07

This is the authoritative project guide. Update this file whenever the architecture, models, datasets, commands, metrics, or deployment process changes.

---

## 1. Project Purpose

Organizations receive many customer complaints through forms, emails, reviews, and support channels. Manually reading, categorizing, prioritizing, and routing every complaint is slow and inconsistent.

Complaint Intelligence analyzes complaint text and produces:

- Complaint category
- Sentiment
- Priority estimate
- Recommended department
- Confidence score when a trained category model is available
- Preprocessed text
- Important terms and category evidence

The project intentionally uses explainable NLP and classical machine learning rather than a large language model.

---

## 2. Current Project Status

### Working components

- CFPB complaint dataset loaded locally
- Text preprocessing with NLTK
- TF-IDF category features using unigrams and bigrams
- Linear SVM category classifier
- Logistic Regression sentiment classifier
- Transparent keyword-based priority rules
- Department recommendation mapping
- Streamlit academic interface
- React + Vite premium interface
- FastAPI inference and analytics API
- Model comparison workflow
- Dashboard filtering and search
- JSON dashboard export
- Confusion matrix data and visual frontend matrix
- TF-IDF category evidence terms
- Transparent risk score and resolution recommendation
- Human feedback capture through `/api/feedback`
- Cached dashboard dataset for faster filtering and refresh
- Validated CSV retraining endpoint
- Saved evaluation artifacts
- Deployment configuration for Render

### Current data and metrics

The current local complaint dataset contains **50,502 complaints** and three categories:

- Credit Reporting Or Other Personal Consumer Reports
- Debt collection
- Mortgage

The current production category model is a **Linear SVM**.

| Metric | Current result |
|---|---:|
| Accuracy | 96.32% |
| Macro precision | 92.39% |
| Macro recall | 94.25% |
| Macro F1 | 93.29% |

The current sentiment baseline uses the **NLTK Twitter Samples** dataset:

| Metric | Current result |
|---|---:|
| Accuracy | 75.00% |
| Macro precision | 75.10% |
| Macro recall | 75.00% |
| Macro F1 | 74.97% |

The sentiment model is a baseline because it was trained on general positive/negative Twitter text, not complaint-specific labels. A complaint-specific sentiment dataset can replace it automatically.

---

## 3. Repository Structure

```text
NLP_Complaint_Analyzer/
|
|-- app.py                         # Streamlit academic interface
|-- api/
|   |-- main.py                    # FastAPI backend and API endpoints
|   |-- __init__.py
|-- frontend/
|   |-- package.json               # React/Vite dependencies and scripts
|   |-- index.html
|   |-- .env.example               # VITE_API_URL example
|   |-- src/
|       |-- main.jsx               # React application and views
|       |-- styles.css              # Premium frontend styling
|-- src/
|   |-- preprocessing.py           # Cleaning, stop words, lemmatization, keywords
|   |-- classifier.py               # Saved category model inference and evidence terms
|   |-- sentiment.py                # Saved sentiment model plus fallback indicators
|   |-- priority.py                 # Explainable HIGH/MEDIUM/LOW rules
|   |-- department.py               # Category-to-department mapping
|   |-- __init__.py
|-- data/
|   |-- complaints.csv              # Local CFPB dataset; do not commit large/private data
|   |-- dataURL.txt                # CFPB source URL
|   |-- sentiment_complaints_template.csv
|   |-- sentiment_complaints.csv    # Optional complaint-specific sentiment data
|-- models/
|   |-- complaint_classifier.joblib
|   |-- tfidf_vectorizer.joblib
|   |-- evaluation_metrics.json
|   |-- model_comparison.json
|   |-- sentiment_model.joblib
|   |-- sentiment_vectorizer.joblib
|   |-- sentiment_metrics.json
|-- notebooks/
|   |-- customer-complaint-NLP-text-classification.ipynb  # Original reference work
|-- tests/
|   |-- test_pipeline.py
|-- train_model.py                 # Category model training and evaluation
|-- evaluate_models.py             # Logistic Regression/SVM/Naive Bayes comparison
|-- train_sentiment.py             # Sentiment model training
|-- README.md                      # Short project README
|-- PROJECT_EXPLANATION.md         # Viva-oriented explanation
|-- DEPLOYMENT.md                  # Local and public deployment guide
|-- render.yaml                    # Render service configuration
|-- requirements.txt               # Python dependencies
|-- .gitignore
|-- LICENSE
```

The repository also contains local virtual environments such as `.venv/` and `venv/`. These are ignored and should not be committed.

---

## 4. System Architecture

There are two supported interfaces using the same Python NLP assets.

### Streamlit path

```text
User
  |
  v
Streamlit app.py
  |
  +--> src/preprocessing.py
  +--> src/classifier.py --> models/complaint_classifier.joblib
  +--> src/sentiment.py  --> models/sentiment_model.joblib
  +--> src/priority.py
  +--> src/department.py
  +--> dashboard data and charts
```

### React + FastAPI path

```text
User
  |
  v
React/Vite frontend
  |
  v
FastAPI api/main.py
  |
  +--> preprocessing
  +--> category model
  +--> sentiment model
  +--> priority rules
  +--> department mapping
  +--> analytics artifacts and CSV
```

The React + FastAPI path is the preferred polished product interface. Streamlit remains useful for a simple academic demonstration and fallback.

---

## 5. NLP Pipeline

### 5.1 Text preprocessing

`src/preprocessing.py` performs:

1. Convert text to lowercase
2. Remove URLs
3. Remove punctuation and non-alphabetic characters
4. Normalize whitespace
5. Remove English stop words
6. Remove one-character tokens
7. Remove repeated `x` tokens often used for redacted information
8. Lemmatize words using WordNet
9. Return normalized text

The same preprocessing function is used during training and inference to keep the feature space consistent.

### 5.2 TF-IDF

The category model uses:

```text
max_features = 10,000
ngram_range = (1, 2)
min_df = 2
```

This means the model learns from both individual words and two-word phrases. TF-IDF gives higher importance to terms that are useful for a complaint while reducing the influence of terms appearing everywhere.

### 5.3 Category classification

The current category model is:

```text
LinearSVC
class_weight = balanced
max_iter = 5000
```

The data split is:

```text
75% training
25% testing
random_state = 42
stratified by Product
```

The selected model was chosen after comparing:

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Linear SVM | 96.32% | 93.29% |
| Logistic Regression | 94.08% | 90.09% |
| Naive Bayes | 89.55% | 83.55% |

### 5.4 Sentiment analysis

`train_sentiment.py` trains a separate TF-IDF + Logistic Regression model.

Default source:

```text
NLTK Twitter Samples
```

Optional complaint-specific source:

```text
data/sentiment_complaints.csv
```

Required columns:

```text
text,sentiment
```

Allowed labels:

```text
POSITIVE
NEGATIVE
NEUTRAL
```

If the optional complaint dataset exists, it is used. Otherwise, the NLTK baseline is used. If sentiment model artifacts are unavailable during inference, `src/sentiment.py` falls back to transparent positive/negative keyword indicators.

Important limitation: the current trained baseline has only POSITIVE and NEGATIVE labels. Neutral output remains available through the fallback logic and should not be described as a trained neutral classifier until neutral-labeled training data is supplied.

### 5.5 Priority estimation

Priority is currently rule-based, not a scientifically validated ML model.

- `HIGH`: fraud, unauthorized, blocked, security, payment, refund, urgent, and similar terms
- `MEDIUM`: delay, late, error, issue, wrong, missing, problem, and similar terms
- `LOW`: no high or medium indicator detected

The API returns the terms that triggered the priority decision.

### 5.6 Department recommendation

The mapping is intentionally simple and explainable:

- Credit reporting -> Credit & Reporting Support
- Debt collection -> Debt Resolution Team
- Mortgage -> Mortgage Support
- Billing/payment -> Billing & Payments
- Technical issues -> Technical Support
- Delivery/shipping -> Delivery & Shipping
- Account issues -> Account Support
- Unknown categories -> Other

---

## 6. Data Contracts

### Category dataset

The category training CSV must contain:

```text
Consumer complaint narrative
Product
```

The current file is:

```text
data/complaints.csv
```

### Sentiment dataset

The optional sentiment CSV must contain:

```text
text
sentiment
```

Example:

```csv
text,sentiment
"The incorrect information was never fixed",NEGATIVE
"The support team solved my issue",POSITIVE
"I received a response from support",NEUTRAL
```

Never commit sensitive customer complaints, API keys, or private data.

---

## 7. Training Commands

Activate the project environment from the repository root:

```powershell
cd "C:\Users\HARSHAL BARHATE\OneDrive\Desktop\NLP_Complaint_Analyzer"
.\.venv\Scripts\Activate.ps1
```

### Train the production category model

```powershell
python train_model.py
```

This creates or updates:

```text
models/complaint_classifier.joblib
models/tfidf_vectorizer.joblib
models/evaluation_metrics.json
```

### Compare category models

```powershell
python evaluate_models.py
```

This creates or updates:

```text
models/model_comparison.json
```

### Train sentiment

```powershell
python train_sentiment.py
```

This creates or updates:

```text
models/sentiment_model.joblib
models/sentiment_vectorizer.joblib
models/sentiment_metrics.json
```

### Run tests

```powershell
python -m pytest -q tests\test_pipeline.py
```

The current verified suite contains five tests covering preprocessing, priority, sentiment, and department routing.

---

## 8. Running the Applications

### 8.1 Streamlit

```powershell
python -m streamlit run app.py
```

Use the local URL shown by Streamlit, normally:

```text
http://localhost:8501
```

Streamlit includes:

- Analyzer page
- Sample complaints
- Category, sentiment, priority, and department results
- NLP interpretation
- Analysis history
- JSON analysis download
- Dashboard charts
- Dataset filtering
- Evaluation metrics
- Confusion matrix table
- Complaint records

### 8.2 React + FastAPI

Open two terminals.

Terminal 1, from the repository root:

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.main:app --reload --port 8000
```

API documentation:

```text
http://localhost:8000/docs
```

Terminal 2:

```powershell
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

If the API uses another port, create `frontend/.env` from `.env.example`:

```text
VITE_API_URL=http://localhost:8523
```

The frontend includes:

- Premium branded navbar
- Complaint analyzer
- Sample complaint buttons
- Animated analysis state
- Category, sentiment, priority, and department cards
- Confidence meter
- NLP evidence terms
- Analysis history
- Dataset analytics
- Category/search filters
- JSON dashboard export
- Model comparison chart
- Evaluation profile chart
- Confusion matrix visualization
- Recent complaint records

---

## 9. FastAPI API Reference

### Health

```http
GET /api/health
```

Returns category and sentiment model readiness.

### Analyze complaint

```http
POST /api/analyze
Content-Type: application/json

{"text": "A debt collector keeps contacting me about a debt I already paid."}
```

Returns category, confidence, sentiment, priority, department, processed text, keywords, category evidence terms, risk score, and resolution recommendation.

### Analysis feedback

```http
POST /api/feedback
Content-Type: application/json

{"complaint_text": "...", "predicted_category": "Debt collection", "predicted_priority": "HIGH", "helpful": true}
```

Stores human review feedback locally in an ignored JSONL file for future model improvement.

### Dashboard

```http
GET /api/dashboard
GET /api/dashboard?category=Mortgage
GET /api/dashboard?search=payment
```

Returns evaluation metrics, model comparison, dataset totals, signal distributions, and up to 100 complaint records.

### Retrain category model

```http
POST /api/retrain
Content-Type: multipart/form-data
```

Upload a valid category CSV. The endpoint validates the file, requires at least 20 rows and two categories, trains a Linear SVM, and saves new artifacts after successful training.

Current limitation: this endpoint validates dataset structure but does not yet compare the new model against the previous model before replacement. Add model rollback/comparison before exposing it publicly.

---

## 10. Deployment

Deployment files:

- `render.yaml`
- `DEPLOYMENT.md`
- `frontend/.env.example`

The intended public architecture is:

```text
React static site -> FastAPI service -> saved Python models
```

On Render:

1. Push the repository to GitHub.
2. Create a Render Blueprint from `render.yaml`.
3. Deploy the Python API service.
4. Copy its public URL.
5. Set `VITE_API_URL` on the frontend service to that API URL.
6. Redeploy the frontend.

The local dataset is approximately 75 MB. Hosting providers may have repository, build, or memory limits. For public deployment, consider storing the dataset externally and deploying only model artifacts and evaluation files.

Before production use, add:

- Authentication
- Rate limiting
- Privacy controls
- Request logging without complaint text
- HTTPS
- Dataset/model versioning
- Rollback for retraining

This remains an academic demonstration, not a production customer-support system.

---

## 11. Testing Checklist

### Category model

- [ ] Train from `data/complaints.csv`
- [ ] Confirm model artifacts exist
- [ ] Confirm metrics are generated
- [ ] Test one debt collection complaint
- [ ] Test one mortgage complaint
- [ ] Test one credit reporting complaint

### Sentiment model

- [ ] Confirm sentiment artifacts exist
- [ ] Confirm `model_used` is true in API output
- [ ] Test negative complaint
- [ ] Test positive text
- [ ] Test fallback if artifacts are temporarily absent

### API

- [ ] `/api/health` returns `status=ok`
- [ ] `/api/analyze` returns category and sentiment
- [ ] `/api/dashboard` returns total and category groups
- [ ] Filtered dashboard returns reduced records
- [ ] Retraining rejects invalid CSV

### Frontend

- [ ] Navbar navigation works
- [ ] Analyzer displays results
- [ ] Analytics loads without freezing
- [ ] Category filter works
- [ ] Search works
- [ ] Dashboard export downloads
- [ ] Confusion matrix renders
- [ ] Mobile layout remains readable

### Streamlit

- [ ] Analyzer works
- [ ] Dashboard loads with the 50,502-row dataset
- [ ] Evaluation metrics appear
- [ ] Confusion matrix table appears
- [ ] Charts do not overlap

---

## 12. Current Limitations

1. Category classification currently covers only three categories because of the selected local dataset.
2. Sentiment baseline is trained on general Twitter text unless complaint-specific labels are supplied.
3. Sentiment training currently has positive and negative labels by default; neutral needs labeled data.
4. Priority is keyword-based and not externally validated.
5. Department recommendation is a deterministic mapping, not a trained routing model.
6. Confidence for Linear SVM is a transformed decision-margin estimate, not a calibrated probability.
7. The retraining endpoint does not yet support automatic rollback if the new model is worse.
8. The frontend bundle includes chart dependencies and produces a Vite chunk-size warning; code splitting can optimize this later.
9. The full complaint dataset is local and should not be committed to public repositories without reviewing privacy and size concerns.
10. Public deployment needs security and privacy hardening.

---

## 13. Recommended Future Work

### Highest-value next work

1. Collect and label complaint-specific sentiment data.
2. Retrain and compare sentiment models.
3. Add per-category precision, recall, and F1 tables to the React dashboard.
4. Calibrate category confidence scores.
5. Add retraining rollback based on macro F1.
6. Add model version and training timestamp metadata.
7. Add automated API tests with `httpx`.
8. Add frontend end-to-end tests.
9. Add true heatmap axis labels to the confusion matrix.
10. Add export to CSV and formatted PDF/report output.

### Do not add yet

Avoid RAG, FAISS, LLM agents, microservices, Kubernetes, authentication systems, databases, or cloud complexity unless the project scope changes. They do not improve the core academic NLP contribution enough to justify the extra complexity at this stage.

---

## 14. Viva Explanation

### Why NLP?

Complaints are written in natural language. NLP converts that language into normalized text and numerical features so a machine-learning model can identify patterns.

### Why TF-IDF?

TF-IDF is lightweight, interpretable, and effective for text classification. It represents how important a word or phrase is to a complaint relative to the dataset.

### Why bigrams?

Single words can lose meaning. Bigrams preserve useful phrases such as `debt collection`, `credit report`, and `payment issue`.

### Why Linear SVM?

The model performed best in the actual comparison, reaching 96.32% accuracy and 93.29% macro F1 on the held-out test set.

### Why macro metrics?

Macro averaging gives each category equal importance, which is useful when category sizes are imbalanced.

### Is priority an ML model?

No. Priority is a transparent rule-based layer. It must be presented honestly as an explainable heuristic, not as a validated trained model.

### Is sentiment complaint-specific?

The current baseline is trained on NLTK Twitter Samples. The project supports replacing it with a complaint-specific labeled CSV, which is the recommended improvement.

### What does the confusion matrix show?

Rows are actual categories and columns are predicted categories. It shows where the classifier is correct and which categories it confuses.

---

## 15. Update Protocol

Whenever a future change is made, update this guide in the same change set.

### If code changes

Update:

- Architecture section
- API reference if endpoints change
- Running instructions if commands change
- Testing checklist
- Limitations if behavior changes

### If a model is retrained

Update:

- Dataset row count
- Model name
- Training date
- Accuracy, precision, recall, and F1
- Confusion matrix labels/values
- Model comparison results
- Model artifact names

### If the UI changes

Update:

- Interface features
- Screens or navigation
- Frontend run instructions
- Frontend testing checklist

### If deployment changes

Update:

- Deployment provider
- Environment variables
- Build/start commands
- Public URL
- Privacy and security notes

**Rule:** Do not report a metric, feature, or deployment state in this file unless it was produced by actual execution or is clearly labeled as planned.
