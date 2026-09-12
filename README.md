# Complaint Intelligence

Complaint Intelligence is a full-stack NLP project for analyzing customer complaints using classical machine learning and explainable text processing. It classifies complaint text into categories, estimates sentiment, identifies urgency, recommends the most suitable department, and surfaces a premium dashboard for monitoring complaint trends.

The project is designed for academic use, product demos, and practical experimentation. It supports both a simple Streamlit app and a polished React + FastAPI interface that exposes the same backend logic through a modern frontend.

## Screenshots

Add your screenshots here later for the dashboard, complaint analysis result, and model output views.

```text
[Dashboard Screenshot Placeholder]
[Analysis Result Screenshot Placeholder]
[Analytics / Insights Screenshot Placeholder]
```

You can replace these placeholders with images such as:

- `docs/screenshots/dashboard.png`
- `docs/screenshots/analysis-result.png`
- `docs/screenshots/analytics.png`

Example Markdown:

```md
![Dashboard Preview](docs/screenshots/dashboard.png)
![Analysis Result](docs/screenshots/analysis-result.png)
```

---

## 1. Project Overview

Organizations receive a large volume of complaints across billing, credit reporting, debt collection, mortgage, servicing, and technical product issues. Reading every complaint manually is slow, inconsistent, and expensive.

This project automates the first layer of complaint handling by:

- cleaning and standardizing the complaint text
- extracting key complaint signals and keywords
- predicting the complaint category
- estimating sentiment
- assigning a priority level
- recommending a department or resolution path
- presenting the output in a dashboard or demo UI

The system uses explainable NLP methods instead of opaque black-box deep learning models. This is useful for a student project, an internal support tool, and a clear academic explanation of the pipeline.

---

## 2. Key Features

### Core NLP features

- text preprocessing and normalization
- stop-word removal and lemmatization
- TF-IDF vectorization with unigrams and bigrams
- complaint category classification
- sentiment analysis
- urgency/priority estimation
- recommended department mapping
- risk scoring and structured resolution suggestions
- explainable keyword and category evidence output

### Product features

- premium dark React dashboard
- FastAPI backend with health and analysis endpoints
- live complaint analysis form
- dashboard filtering and summary views
- JSON and CSV-ready evaluation outputs
- human feedback capture endpoint for future improvement
- retraining flow via uploaded CSV dataset
- model readiness and metrics checks

### Research / academic features

- model comparison workflow
- confusion matrix and evaluation metrics
- explainable output for viva and presentation
- modular project structure for training and inference
- separate sentiment model pipeline

---

## 3. Technical Stack

### Python

- Python 3.11+
- pandas
- numpy
- scikit-learn
- joblib
- NLTK
- FastAPI
- Uvicorn
- matplotlib
- seaborn
- streamlit

### Frontend

- React
- Vite
- JavaScript / JSX
- CSS styling
- Recharts for dashboard visuals
- Lucide icons

### ML approach

The project primarily uses classical machine learning models:

- Linear SVM for complaint category prediction
- TF-IDF for text feature extraction
- Logistic Regression for sentiment classification
- keyword-based priority logic
- rule-based department and risk recommendation logic

This keeps the system transparent, easy to explain, and suitable for academic demonstration.

---

## 4. Project Structure

```text
NLP_Complaint_Analyzer/
├── app.py                            # Streamlit demo interface
├── train_model.py                   # Category model training and evaluation
├── train_sentiment.py               # Sentiment training workflow
├── evaluate_models.py               # Model comparison script
├── requirements.txt                 # Python dependencies
├── README.md                        # Project overview and setup guide
├── MASTER_PROJECT_GUIDE.md          # Living technical source of truth
├── PROJECT_EXPLANATION.md           # Viva/explanation document
├── MINI_PROJECT_REPORT.md           # Academic report summary
├── DEPLOYMENT.md                    # Local/public deployment notes
├── render.yaml                      # Render deployment config
├── LICENSE
├── .gitignore
├── api/
│   ├── __init__.py
│   └── main.py                      # FastAPI backend and endpoints
├── frontend/
│   ├── package.json                 # Vite + React app config
│   ├── index.html
│   ├── .env.example
│   └── src/
│       ├── main.jsx                 # Premium React app UI
│       └── styles.css               # App styling and premium theme
├── src/
│   ├── __init__.py
│   ├── classifier.py                # Category prediction + evidence terms
│   ├── department.py                # Department recommendation mapping
│   ├── preprocessing.py             # Text cleaning and keyword extraction
│   ├── priority.py                  # Priority estimation
│   ├── sentiment.py                 # Sentiment logic and model loading
│   └── insights.py                  # Risk score + recommendation logic
├── data/
│   ├── complaints.csv               # Local CFPB complaint dataset
│   ├── dataURL.txt                  # Original data source
│   ├── sentiment_complaints_template.csv
│   ├── sentiment_complaints.csv     # Optional complaint sentiment dataset
│   └── feedback.jsonl               # Human-review feedback logging
├── models/
│   ├── complaint_classifier.joblib
│   ├── tfidf_vectorizer.joblib
│   ├── sentiment_model.joblib
│   ├── sentiment_vectorizer.joblib
│   ├── evaluation_metrics.json
│   ├── model_comparison.json
│   └── sentiment_metrics.json
├── notebooks/
│   └── customer-complaint-NLP-text-classification.ipynb
├── tests/
│   └── test_pipeline.py
└── .venv/                           # local environment, not committed
```

---

## 5. How It Works

The project follows a simple end-to-end pipeline:

1. A user enters a complaint narrative.
2. The text is preprocessed using normalization, lowercase conversion, stop-word removal, and lemmatization.
3. TF-IDF features are generated.
4. The category model predicts the complaint type.
5. The sentiment model estimates positive, negative, or neutral emotion.
6. Priority rules determine the urgency level.
7. The department mapping recommends the most suitable team.
8. Risk and resolution recommendations are generated.
9. Results are returned via both the Streamlit interface and the FastAPI API.

---

## 6. Dataset and Training Notes

The main complaint dataset is based on Consumer Financial Protection Bureau (CFPB) complaint narratives and product labels. The repository expects a local data file in:

```text
data/complaints.csv
```

The project also supports a complaint-specific sentiment dataset in:

```text
data/sentiment_complaints.csv
```

This sentiment dataset is optional. If it is not present, the application uses the saved general sentiment model and falls back to keyword-based interpretation when needed.

---

## 7. Installation

Clone the repository and create a virtual environment.

### Windows PowerShell

```powershell
cd C:\path\to\NLP_Complaint_Analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux / macOS

```bash
cd /path/to/NLP_Complaint_Analyzer
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If NLTK resources are missing, run:

```bash
python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

---

## 8. Running the Application

### Option 1: Streamlit demo

```bash
streamlit run app.py
```

Then open the browser URL shown by Streamlit.

### Option 2: Premium React + FastAPI dashboard

Start the backend API in one terminal:

```powershell
cd C:\path\to\NLP_Complaint_Analyzer
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000 --reload
```

Then start the frontend in a second terminal:

```powershell
cd C:\path\to\NLP_Complaint_Analyzer\frontend
npm install
npm run dev
```

Open the local Vite address, usually:

```text
http://localhost:5173
```

---

## 9. API Endpoints

The FastAPI service exposes the following main endpoints.

### Health check

```http
GET /api/health
```

Returns model readiness and sentiment model availability.

### Complaint analysis

```http
POST /api/analyze
```

Request body:

```json
{
  "text": "My credit report contains incorrect information and no one has fixed it yet."
}
```

Example response:

```json
{
  "category": "Credit Reporting Or Other Personal Consumer Reports",
  "confidence": 0.86,
  "sentiment": {
    "label": "NEGATIVE",
    "score": 0.79,
    "confidence": 0.88,
    "model_used": "saved_model"
  },
  "priority": "HIGH",
  "department": "Credit Reporting",
  "risk": {
    "score": 67,
    "level": "MEDIUM"
  },
  "recommendation": {
    "action": "Review the disputed report entry and verify supporting account records."
  }
}
```

### Feedback capture

```http
POST /api/feedback
```

Stores a human-reviewed complaint record for future retraining or dataset improvement.

### Dashboard summary

```http
GET /api/dashboard
```

Returns overview metrics, category distribution, sentiment counts, priority counts, and sample complaint records.

### Retraining endpoint

```http
POST /api/retrain
```

Accepts a CSV file with complaint text and label columns and retrains the category model if the dataset satisfies the minimum requirements.

---

## 10. Model Training Workflow

### Category model

```bash
python train_model.py
```

This script:

- loads the complaint dataset
- preprocesses the complaint narratives
- splits the data into train/test sets
- vectorizes the text using TF-IDF
- trains the category classifier
- evaluates the model with metrics
- saves the trained model and vectorizer to the `models/` folder

### Sentiment model

```bash
python train_sentiment.py
```

This trains a separate sentiment classifier using a sentiment dataset and saves the model artifacts.

### Model comparison

```bash
python evaluate_models.py
```

This allows comparison among multiple classical models and writes metrics to the saved evaluation files.

---

## 11. Evaluation and Metrics

The project evaluates severity and performance using standard metrics such as:

- accuracy
- precision
- recall
- F1-score
- confusion matrix

The saved evaluation output is typically stored in:

```text
models/evaluation_metrics.json
models/model_comparison.json
```

These metrics are used in both the demo app and the dashboard.

---

## 12. Testing

The project includes focused tests for the text pipeline and core logic.

Run:

```bash
pytest -q
```

or, if using the repository environment:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -q tests\test_pipeline.py
```

---

## 13. Deployment Notes

The project is prepared for local development and can be extended to deployment hosting.

### Local deployment

- backend: FastAPI via uvicorn
- frontend: Vite React app
- static model artifacts are loaded from the local `models/` directory

### Render-style deployment

A deployment configuration is included for static cloud deployment patterns. The project also provides a `render.yaml` setup to support a hosted frontend/backend workflow.

For more detailed deployment steps, see:

- [DEPLOYMENT.md](DEPLOYMENT.md)
- [MASTER_PROJECT_GUIDE.md](MASTER_PROJECT_GUIDE.md)

---

## 14. Design Philosophy

This project intentionally chooses transparency over complexity:

- no hidden LLM call chain
- no opaque prediction black box
- explainable features and keyword signals
- easy debugging and academic explanation
- quick deployment and local testing

This makes it ideal for learning, demonstrating NLP workflows, and building a simple complaint-handling product without deep infrastructure complexity.

---

## 15. Current Status

The repository currently includes:

- trained category model artifacts
- trained sentiment model artifacts
- premium dashboard interface
- FastAPI analysis backend
- feedback logging
- dashboard analytics
- retraining workflow
- validation tests

The system is ready for local demonstration and further extension with more complaint-specific sentiment labeling or production-grade deployment hardening.

---

## 16. Future Improvements

Potential next steps include:

- complaint-specific sentiment dataset collection and retraining
- priority model training from historical labels
- better department routing rules
- authentication and user access control for production deployment
- rate limiting and request logging
- more analytics charts and export features
- stronger model monitoring and drift tracking
- public deployment via Docker or cloud hosting

---

## 17. References

- Consumer Financial Protection Bureau complaint data
- Classical NLP and machine learning techniques
- TF-IDF text classification methods
- Explainable complaint routing and support systems

---

## 18. Project Documentation

For the latest architecture, data details, API behavior, deployment notes, and project status, see:

- [MASTER_PROJECT_GUIDE.md](MASTER_PROJECT_GUIDE.md)
- [PROJECT_EXPLANATION.md](PROJECT_EXPLANATION.md)
- [MINI_PROJECT_REPORT.md](MINI_PROJECT_REPORT.md)

This repository is intended as an academic and practical demonstration of intelligent customer complaint analysis with a modern user interface and an explainable machine learning pipeline.
