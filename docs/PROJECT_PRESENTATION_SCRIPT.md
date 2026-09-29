# Complaint Intelligence: Project Presentation Script

**Purpose:** Ready-to-refer presentation and viva notes  
**Suggested duration:** 9–12 minutes, including a short live demo  
**Project:** NLP-Based Intelligent Customer Complaint Classification and Sentiment Analysis System

Use the quoted sections as the spoken script. The notes below each section are cues; you do not need to read every note aloud. Add your guide and course details before presenting if required.

> **Separate Experiment 9 requirement:** After the report is finalized and formatted, print the complete report and attach it in the Experiment 9 lab file. The Experiment 10 slide deck is a separate deliverable.

---

## Before the Presentation

### Verify the application

From the repository root, start the API in one PowerShell terminal:

```powershell
.\.venv\Scripts\Activate.ps1
python -m uvicorn api.main:app --reload --host 127.0.0.1 --port 8000
```

In another terminal, start the React interface:

```powershell
cd frontend
npm run dev
```

Open the URL printed by Vite. It is usually `http://localhost:5173`; if that port is occupied, Vite may select another one. Confirm the API at `http://127.0.0.1:8000/api/health`. The health response should show `"status":"ok"` and whether the saved models are available.

**Presentation check:** The API allows local Vite origins on ports 5173 and 5174. If Vite selects another port, browser requests may be blocked by CORS. For the live demo, use one of those ports or add the selected local origin to `allow_origins` in `api/main.py` and restart the API.

Do not retrain models just before the presentation. Use the saved model artifacts unless the project specifically needs a new training run. Keep a few sample complaints ready in case the live API or internet connection is unavailable.

### Suggested sample complaints

- **Credit reporting:** “The credit report contains incorrect information and my dispute was not fixed.”
- **Debt collection:** “A debt collector keeps contacting me about a debt that I already paid.”
- **Mortgage:** “My mortgage payment was recorded incorrectly and I need help correcting it.”

---

## Presentation at a Glance

| Section | Approximate time |
|---|---:|
| Introduction and problem | 1 minute |
| Objectives and project scope | 1 minute |
| Architecture and NLP workflow | 2 minutes |
| Models and evaluation | 2 minutes |
| Application demonstration | 2–3 minutes |
| Limitations, future work, conclusion | 1–2 minutes |
| Viva questions | As requested |

## Experiment 10 Slide Plan

Keep the PowerPoint to **eight slides maximum**. The final two slides are reserved exclusively for the project demonstration.

The completed [updated eight-slide PowerPoint deck](EXP10_COMPLAINT_INTELLIGENCE_UPDATED.pptx) is in this folder. Its editable source generator is [build_exp10_presentation.py](build_exp10_presentation.py).

| Slide | Content |
|---:|---|
| 1 | Title page, presenter name, roll number, and project identity |
| 2 | **INTRODUCTION & OBJECTIVES**: problem, purpose, and scope |
| 3 | **DATASET & NLP PIPELINE**: CFPB data, labels, preprocessing, and TF-IDF |
| 4 | **SYSTEM ARCHITECTURE**: React, FastAPI, Python modules, and artifacts |
| 5 | **MODEL TRAINING & EVALUATION**: baselines, metrics, and sentiment caveat |
| 6 | **TECH STACK & IMPLEMENTATION**: technology roles and human review |
| 7 | **PROJECT DEMONSTRATION - DEMO 01**: analyzer screenshot and prediction output |
| 8 | **PROJECT DEMONSTRATION - DEMO 02**: analytics screenshot and project summary |

## Slide-by-Slide Speaking Script

This is the short read-aloud version aligned with the PowerPoint. The detailed explanations and viva answers later in this file are backup notes if the examiner asks for more depth.

### Slide 1 - Complaint Intelligence

> Good morning/afternoon. I am Harshal Vasudev Barhate, Roll No. 3. Today I am presenting my NLP mini-project, Complaint Intelligence. The project analyzes customer complaint text and turns it into structured, human-reviewable triage information.

### Slide 2 - Introduction & Objectives

> Customer complaints arrive as free-form text and can be slow to review and route manually. This project aims to support the first stage of complaint handling by predicting a category, identifying sentiment and urgency signals, and recommending a department and next action. It is a decision-support tool; a person remains responsible for reviewing the result.

### Slide 3 - Dataset & NLP Pipeline

> The category model uses complaint narratives and product labels from the CFPB Consumer Complaint Database. The current local evaluation contains approximately 50,502 records across Credit Reporting or Other Personal Consumer Reports, Debt collection, and Mortgage. We normalize and clean text, remove stop words, and lemmatize it. TF-IDF then represents unigrams and bigrams numerically for classification.

### Slide 4 - System Architecture

> The React and Vite frontend sends JSON requests to FastAPI. FastAPI validates each request and coordinates the shared Python modules for preprocessing, category prediction, sentiment, priority, department mapping, risk, and recommendations. Trained models and evaluation metrics are saved as files. Training is separate from inference, so the app loads saved artifacts instead of retraining for every complaint.

### Slide 5 - Model Training & Evaluation

> We compare Linear SVM, Logistic Regression, and Naive Bayes using a stratified train/test split and accuracy, macro precision, macro recall, and macro F1. Linear SVM is the selected category model, with 96.32 percent accuracy and 93.29 percent macro F1 on the saved evaluation split. The sentiment baseline scores 75 percent accuracy on NLTK Twitter Samples, which is general Twitter text rather than complaint-specific data, so sentiment needs further domain validation.

### Slide 6 - Tech Stack & Implementation

> Python, Pandas, NLTK, and scikit-learn implement text processing and machine learning. FastAPI, Pydantic, and Uvicorn provide the validated backend API. React, Vite, Recharts, and CSS provide the analyzer and analytics interface. Joblib saves and loads model artifacts, and Pytest checks the core pipeline. Priority, historical analytics signals, department routing, and risk recommendations use transparent rules and must be reviewed by a person.

### Slide 7 - Project Demonstration: Complaint Analyzer

> This is a sample debt-collection complaint. The application predicts Debt collection, identifies negative sentiment, assigns HIGH priority, recommends the Debt Resolution Team, and displays the evidence terms and next action. The confidence indicator is derived from the Linear SVM decision score; it is not a calibrated probability. This example shows the system's individual-complaint workflow.

**Live narration cue:** Enter the displayed sample complaint, select **Analyze complaint**, and point to category, sentiment, priority, department, evidence, risk, and recommended action.

### Slide 8 - Project Demonstration: Analytics & Summary

> The analytics dashboard summarizes the local complaint dataset and shows the saved model comparison and evaluation profile. The current dataset contains 50,502 rows; the saved category model has 96.32 percent accuracy and 93.29 percent macro F1. The model comparison and confusion matrix help explain performance. Historical sentiment and priority distributions are fast keyword-derived summaries, not predictions from running the models over every row. In summary, this project combines NLP, classical machine learning, an API, and a user interface to support human-reviewed complaint triage. Thank you; I am ready for your questions.

**Live narration cue:** Show the Analytics page, point to the dataset total, model metrics, comparison charts, and confusion matrix. Close with the human-review limitation.

---

## 1. Opening

> Good morning/afternoon. I am **Harshal Vasudev Barhate**, Roll No. **3**, presenting my mini-project, **Complaint Intelligence: An NLP-Based Customer Complaint Analyzer**.
>
> This project demonstrates how Natural Language Processing and classical machine learning can help organize customer complaints. Given a written complaint, the system predicts its category, estimates sentiment and urgency, recommends a department, and suggests a next action. The application also provides dashboard analytics to review complaint patterns and model performance.

**Cue:** Briefly show the application landing view. Explain that the system assists a reviewer; it does not make the final customer-service decision.

---

## 2. Problem Statement and Motivation

> Organizations receive complaints through forms, emails, websites, and support channels. These complaints are usually written as free-form text. A support employee has to read each complaint, understand the issue, decide how urgent it is, and route it to the correct team.
>
> When complaint volumes increase, manual classification can become slow and inconsistent. Similar complaints may be assigned different categories, and urgent cases can be overlooked. The motivation for this project is to automate the first stage of complaint triage and provide a consistent, reviewable recommendation.
>
> The system is designed as a decision-support tool. A human support employee should review the result before communicating with a customer or taking action.

**If asked about project scope:** This prototype focuses on text classification and first-level routing. It does not resolve the complaint, contact the customer, or replace a support agent.

---

## 3. Objectives

> The main objective is to convert unstructured complaint text into useful, structured information. The specific objectives are:
>
> 1. Clean complaint narratives using a consistent NLP preprocessing pipeline.
> 2. Predict a complaint product category using supervised machine learning.
> 3. estimate sentiment and provide transparent urgency indicators.
> 4. Recommend a department and a human-reviewable next action.
> 5. Show results through an interactive application and dashboard.
> 6. Evaluate the category model using accuracy, precision, recall, macro F1, and a confusion matrix.
>
> The project uses interpretable classical NLP methods rather than relying on a generative AI model, so that the workflow can be explained and inspected.

---

## 4. Dataset and Labels

> The category-classification workflow is based on the Consumer Financial Protection Bureau, or CFPB, Consumer Complaint Database. The complaint narrative is the text input, and the product field is the category label.
>
> The currently saved model covers three categories: Credit Reporting or Other Personal Consumer Reports, Debt collection, and Mortgage. The local dataset used for the saved evaluation contains approximately 50,502 complaint records. The original dataset is larger and may be downloaded separately; dataset availability can vary between repository copies.
>
> The project also has a separate sentiment workflow. The current saved sentiment model was trained on NLTK Twitter Samples, which contains general positive and negative text. This is useful as a baseline, but it is not complaint-domain data. I will discuss this as a limitation rather than claiming the sentiment score is fully validated for financial complaints.

**Cue:** The category labels come from the selected training data; department mapping may contain additional support categories, but the saved classifier currently predicts the three labels above.

---

## 5. System Architecture

> The project has one user-facing application: a React and Vite dashboard that sends requests to a FastAPI backend. The backend calls the shared Python analysis modules and loads saved model artifacts.
>
> The API coordinates preprocessing, category prediction, sentiment, priority rules, department mapping, risk scoring, recommendations, dashboard summaries, feedback capture, and CSV-based category retraining. Trained models and evaluation results are stored as files in the models directory.

```mermaid
flowchart LR
  User[Reviewer]
  React[React + Vite dashboard]
  API[FastAPI service]
  Prep[Text preprocessing]
  Category[TF-IDF + Linear SVM]
  Sentiment[Sentiment model or fallback]
  Rules[Priority, department, risk, recommendation]
  Files[(Model artifacts and evaluation files)]
  Data[(Complaint CSV)]
  Feedback[(Local feedback JSONL)]
  User --> React
  React -->|HTTP and JSON| API
  API --> Prep
  API --> Category
  API --> Sentiment
  API --> Rules
  Category --> Files
  Sentiment --> Files
  API --> Data
  API --> Feedback
```

**Cue:** Point out that model artifacts are loaded for inference; the app does not retrain a model for every complaint.

### Detailed architecture explanation

> Architecturally, this is a modular application with two presentation options and one shared Python analysis layer. It is not a collection of separate microservices. The React frontend and FastAPI backend are separate processes during local development, while the API's NLP modules run together in one Python service.
>
> The presentation layer is the React dashboard. It sends JSON requests to FastAPI over HTTP. FastAPI orchestrates the classifier, preprocessing, sentiment, priority, department, and insight modules in the Python service.
>
> In the API layer, FastAPI defines the endpoints. Pydantic request models validate complaint text, feedback fields, and request length. CORS settings control which browser origins may call the API. The retraining endpoint accepts a multipart CSV upload and validates it before training.
>
> The application or domain layer contains small modules with separate responsibilities: preprocessing standardizes text; the classifier loads the saved TF-IDF vectorizer and Linear SVM; sentiment loads its own model or uses a fallback; priority checks urgency terms; department maps a category to a support team; and insights combines signals into risk and resolution recommendations.
>
> The data and artifact layer is file-based. Joblib stores trained models and vectorizers, JSON files store evaluation metrics and comparisons, the complaint CSV feeds dashboard summaries, and feedback is appended to a local JSON Lines file. There is no application database in the current version.

### Component responsibilities

| Layer | Component | Responsibility |
|---|---|---|
| Presentation | React + Vite | Analyzer and analytics pages, theme and sidebar controls, chart rendering, filters, feedback interaction |
| API | FastAPI | HTTP endpoints, request/response handling, dashboard assembly, feedback writing, category retraining |
| Validation | Pydantic | Enforces API request schemas and complaint text length bounds |
| NLP | Preprocessing | Shared normalization, stop-word removal, token filtering, lemmatization |
| Inference | Classifier and sentiment modules | Loads saved artifacts and produces category/sentiment outputs |
| Decision support | Priority, department, insights modules | Applies transparent routing, priority, risk, and recommendation logic |
| Persistence | Joblib, JSON, CSV, JSONL | Stores models, metrics, source complaint data, and feedback records |
| Training | Training scripts | Fit models offline or on an explicit retraining request; save new artifacts |

### Request lifecycle and API responsibilities

> For an analysis request, the browser sends complaint text as JSON to `/api/analyze`. FastAPI validates the request, then calls the shared Python modules. The response is returned as structured JSON, which React displays in result cards and evidence panels. The dashboard endpoint separately reads saved metrics and the local CSV. Feedback is written as a record for later review; it does not update the model automatically.

| Endpoint | Architecture responsibility |
|---|---|
| `GET /api/health` | Reports API and saved-model readiness |
| `POST /api/analyze` | Orchestrates text analysis and returns the structured prediction |
| `GET /api/dashboard` | Combines saved evaluation artifacts with filtered CSV summaries |
| `POST /api/feedback` | Appends human feedback to `data/feedback.jsonl` |
| `POST /api/retrain` | Validates an uploaded dataset, trains a replacement category model, and updates model artifacts |

### Training and inference are separate

> Training is an offline or explicit maintenance workflow. `train_model.py` prepares labeled complaint rows, splits training and test sets, fits TF-IDF on the training text, trains Linear SVM, evaluates predictions on the held-out set, and saves model and metric artifacts. Inference loads those artifacts and analyzes each new complaint without repeating training. Sentiment has its own training script and separate artifacts. This separation keeps normal application use fast and makes the model version inspectable.

### Technology stack and purpose

> The stack is divided between the Python NLP backend and the JavaScript user interface. The machine-learning path uses scikit-learn rather than a neural network. Each library has a specific role in the application.

| Technology | Where it is used | Purpose in this project |
|---|---|---|
| Python | API, NLP modules, and training scripts | Backend language for data preparation, model training, inference, and rules |
| Pandas | Training, dashboard summaries, CSV uploads | Reads complaint CSVs, cleans columns, filters rows, and builds summary tables |
| NumPy | Category classifier helper | Handles numeric decision scores when deriving a Linear SVM confidence indicator |
| NLTK | Preprocessing and sentiment training | English stop words, WordNet lemmatization, and the Twitter Samples baseline corpus |
| scikit-learn | `train_model.py`, `train_sentiment.py`, API retraining | TF-IDF, LinearSVC, Logistic Regression, train/test splitting, and evaluation metrics |
| Joblib | `models/` loading and saving | Persists trained estimators and fitted vectorizers between runs |
| FastAPI | `api/main.py` | Defines the HTTP API used by the React frontend |
| Pydantic | API request models | Validates request fields and input bounds before analysis/retraining |
| Uvicorn | Local API command and deployment | Runs the FastAPI application as an ASGI server |
| `python-multipart` | `/api/retrain` | Parses uploaded CSV files sent as multipart form data |
| React | `frontend/src/main.jsx` | Builds the interactive analyzer, results, navigation, and analytics views |
| Vite | `frontend/package.json` | Runs the frontend development server and builds static production assets |
| Recharts | React analytics view | Renders model comparison and evaluation charts |
| Lucide React | React interface | Supplies consistent interface icons |
| CSS | `styles.css`, `themes.css`, `palette.css`, `readability.css` | Defines component styles, theme behavior, colors, typography, and responsive layouts |
| Matplotlib and Seaborn | Original notebook | Support exploratory plots and visual analysis in the archived notebook |
| Pytest | `tests/test_pipeline.py` | Checks core preprocessing and decision-support behavior |

> The requirements file also lists WordCloud, Keras, and TensorFlow for notebook or experimentation support. The current complaint category and sentiment serving pipelines use scikit-learn; they do not use a neural network.

---

## 6. NLP and Complaint Analysis Workflow

> When a complaint is submitted, the API first validates that the text has between 5 and 5,000 characters. The text is then converted to lowercase, URLs and non-alphabetic characters are removed, whitespace is normalized, English stop words are removed, one-character and repeated redaction tokens are filtered, and the remaining words are lemmatized.
>
> For category prediction, the cleaned text is transformed by the saved TF-IDF vectorizer. The vectorizer represents individual terms and two-word phrases. The Linear SVM then predicts a product category.
>
> Sentiment is analyzed separately. If the sentiment model and vectorizer are available, the saved Logistic Regression model is used. If not, the system falls back to a transparent keyword-based sentiment signal.
>
> Priority is assigned using explicit keyword rules. A high-priority match takes precedence over medium-priority terms; otherwise the priority is low. The predicted category is mapped to a department. Finally, the system combines priority, sentiment, and category-model confidence into a risk indicator and generates a category-aware recommended action.
>
> The API returns the category, confidence indicator, sentiment details, priority and triggering terms, department, processed text, keywords, category evidence terms, model status, risk, and recommendation.

```mermaid
flowchart TD
  A[Complaint text] --> B{Valid length?}
  B -- No --> X[Validation error]
  B -- Yes --> C[Preprocess text]
  C --> D[TF-IDF features]
  D --> E[Linear SVM category]
  C --> F[Sentiment model or keyword fallback]
  C --> G[Priority keyword rules]
  E --> H[Department mapping]
  E --> I[Category evidence and confidence]
  F --> J[Risk calculation]
  G --> J
  H --> K[Recommendation]
  J --> K
  I --> L[Structured response]
  K --> L
```

### Explain the main NLP terms

- **Token:** A word or text unit considered by the NLP pipeline.
- **Stop word:** A common word, such as “the” or “is”, that is often removed because it adds little category information.
- **Lemmatization:** Reduces related word forms to a base dictionary form; for example, “payments” may be reduced to “payment”.
- **TF-IDF:** Term Frequency–Inverse Document Frequency. It assigns greater weight to terms that are informative in a document while reducing the influence of terms that appear frequently across many documents.
- **Unigram:** A single token. **Bigram:** A two-token phrase. Using both can retain useful expressions such as “charged twice” or “account blocked”.
- **Linear SVM:** A Support Vector Machine that separates category feature vectors using linear decision boundaries. It is efficient for sparse, high-dimensional TF-IDF text features.

---

## 7. Model Training and Evaluation

> The category model uses a stratified 75/25 train/test split with a fixed random seed of 42. Stratification helps preserve the class proportions in both sets. TF-IDF uses up to 10,000 features, unigrams and bigrams, and a minimum document frequency of two.
>
> I compared Linear SVM, Logistic Regression, and Naive Bayes. Linear SVM was selected for the saved category model because it achieved the strongest macro F1 among these comparisons while maintaining high accuracy.

### Saved category-model results

| Model | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| Linear SVM | 96.32% | 92.39% | 94.25% | 93.29% |
| Logistic Regression | 94.08% | 86.76% | 94.73% | 90.09% |
| Naive Bayes | 89.55% | 79.61% | 89.15% | 83.55% |

> These values come from the saved evaluation artifacts and the recorded held-out split. They describe this dataset and split; they are not a guarantee of performance on new organizations or future complaints.

### How to explain the metrics

- **Accuracy:** Fraction of all test examples classified correctly.
- **Precision:** Of the examples predicted as a class, how many truly belong to that class.
- **Recall:** Of the examples that truly belong to a class, how many the model found.
- **Macro average:** Calculate a metric separately for each class, then take the unweighted mean. Each category gets equal weight, even if class sizes differ.
- **F1-score:** Harmonic mean of precision and recall. Macro F1 is useful when performance across every category matters, not only the largest category.
- **Confusion matrix:** Shows correct and incorrect predictions by actual and predicted category, helping identify which classes are confused.

### Sentiment baseline results

| Dataset | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| NLTK Twitter Samples | 75.00% | 75.10% | 75.00% | 74.97% |

> This baseline contains positive and negative Twitter examples, not labeled complaint narratives. Therefore, sentiment predictions should be treated as an initial signal. The training script accepts a complaint-specific CSV with `text` and `sentiment` columns for a better domain-specific model.

**Confidence clarification:** The category confidence is derived from Linear SVM decision scores. It is a helpful model-strength indicator, but it is not calibrated as a probability. The current Twitter sentiment training set has positive and negative classes only; a neutral label is available through fallback behavior or a suitable custom three-class dataset.

---

## 8. Application Demonstration Script

### Transition into the demo

> I will now demonstrate the analyzer. I will use a sample complaint so that the input and output are easy to follow.

### Demo step 1: Analyze a complaint

1. Open the **Analyzer** view.
2. Select the sample **Credit reporting**, or paste: “The credit report contains incorrect information and my dispute was not fixed.”
3. Select **Analyze complaint**.
4. Optionally point out the light/dark theme control and the navbar arrow that collapses the sidebar to expand the workspace.

> The result shows the predicted category, sentiment, priority, and recommended department. The details below show the model-confidence indicator, important complaint terms, priority triggers, and category evidence. The application also produces a risk level and a suggested next action. These are triage aids, so an employee should verify them before acting.

### Demo step 2: Explain feedback

1. Point to the helpful/not-helpful feedback control beneath the result.

> Feedback is recorded locally as JSON Lines for later human review. It does not immediately retrain the model. Separating feedback collection from automatic training avoids silently changing the classifier based on unreviewed input.

### Demo step 3: Show analytics

1. Open **Analytics**.
2. Point out the summary metrics, filters, model comparison, evaluation profile, confusion matrix, and recent complaint records.
3. Use a category filter or search if the backend and dataset are available.

> The dashboard combines saved model-evaluation artifacts with summaries derived from the local complaint CSV. The historical sentiment and priority summaries use keyword scans for speed; they do not run the full inference pipeline for every row.

### How the analytics section works

> The analytics page combines two different kinds of information, and it is important to explain the difference. First, model evaluation results come from saved JSON artifacts created during training. Second, complaint-volume summaries are calculated from the local CFPB complaint CSV. The category filter and text search change the complaint summaries, but they do not recalculate or retrain the model metrics.

#### Dataset used by analytics

The current dashboard reads `data/complaints.csv`. It selects only these two columns:

| CSV column | Dashboard name | How it is used |
|---|---|---|
| `Consumer complaint narrative` | `complaint` | Search text and source for historical keyword signals |
| `Product` | `category` | Source for category counts and category filtering |

Rows missing either value are dropped. The local dataset used for the saved evaluation contains approximately 50,502 complaint records across Credit Reporting Or Other Personal Consumer Reports, Debt collection, and Mortgage. The exact total can differ if the local CSV is replaced, filtered, or refreshed.

#### React + FastAPI analytics request

> When I open Analytics, React requests `GET /api/dashboard`. When I change the category or search text, React sends those values as query parameters and requests the endpoint again. The category is an exact match against `Product`. Search is a case-insensitive literal substring match against the complaint narrative; it is not a regular expression. An abort controller cancels an older request if a new filter request replaces it.

> FastAPI loads two saved evaluation files: `models/evaluation_metrics.json` and `models/model_comparison.json`. Separately, it loads the complaint CSV using Pandas, removes incomplete rows, applies the filters, derives historical keyword labels, and builds counts and records. The CSV dataframe is cached in memory for faster requests. Restart the API after replacing the CSV if you need to clear that cache.

```mermaid
sequenceDiagram
  actor Reviewer
  participant UI as React analytics page
  participant API as FastAPI /api/dashboard
  participant JSON as Saved evaluation JSON
  participant CSV as Cached complaint CSV
  Reviewer->>UI: Open analytics or change filters
  UI->>API: GET dashboard with optional category/search
  API->>JSON: Read evaluation metrics and model comparison
  API->>CSV: Select narrative and product columns
  API->>API: Drop missing rows, apply filters, derive keyword signals
  API-->>UI: Return metrics, counts, and up to 100 filtered records
  UI-->>Reviewer: Render cards, charts, matrix, and recent records
```

#### What each dashboard panel displays

| Panel | Source and calculation | How to explain it |
|---|---|---|
| Complaints | Number of CSV rows remaining after the selected filters | Current filtered complaint count; it is not a count of API analyses performed in the current session |
| Accuracy and Macro F1 | `evaluation_metrics.json` from the saved held-out test run | Model evaluation metrics; these do not change when the CSV filter changes |
| Best model | First row of `model_comparison.json` | The saved comparison is ordered with Linear SVM first for the current run |
| Category distribution | `Product` value counts after filtering | Number of complaint rows in each category |
| Sentiment mix | Fast positive/negative keyword scans on complaint narratives | A historical heuristic summary, not output from the saved sentiment classifier |
| Priority mix | High- and medium-priority keyword patterns; unmatched rows remain low | A historical rule-based summary, not a trained priority model |
| Model comparison chart | Accuracy and macro F1 from `model_comparison.json`, converted to percentages | Compares saved model runs on their evaluation split; it is not recomputed from the current filtered complaints |
| Evaluation profile | Accuracy, precision, recall, and F1 from `evaluation_metrics.json` | Shows the current saved model's four metrics. Its donut slices are a visual comparison, not parts of a whole or percentages of complaints |
| Confusion matrix | `labels` and `confusion_matrix` from `evaluation_metrics.json` | Rows represent actual classes and columns represent predicted classes; darker cells indicate larger counts |
| Recent complaint records | First 100 filtered rows returned by the API; React displays the first eight in its current view | Examples for inspection, not the entire dataset |

> If the CSV or model JSON files are missing, the React dashboard can still load, but its complaint summaries or saved evaluation panels may be empty. The API reports model readiness through `/api/health` so the operator can check artifacts before the demonstration.

**Short answer if asked why historical sentiment is not the sentiment model:** Running the saved model over every row would be slower and would make the dashboard metric expensive to recompute. The current dashboard uses transparent keyword scans for a quick overview; the sentiment classifier is used for individual complaint analysis. A future version could precompute and persist model-based historical predictions.

### Demo step 4: Optional retraining explanation

> The API also provides a CSV retraining endpoint. It validates the uploaded dataset, checks that required columns and minimum class counts are present, trains a replacement category model, and updates the saved evaluation artifacts. I would use this only with a reviewed and backed-up dataset.

---

## 9. Important Code Areas

| File | How to describe it |
|---|---|
| `src/preprocessing.py` | Shared text cleaning, stop-word removal, lemmatization, and keyword extraction |
| `src/classifier.py` | Loads the saved classifier and TF-IDF vectorizer; predicts category and evidence terms |
| `src/sentiment.py` | Loads sentiment artifacts when available and otherwise uses keyword fallback |
| `src/priority.py` | Transparent HIGH / MEDIUM / LOW priority rules |
| `src/department.py` | Maps predicted categories to support departments |
| `src/insights.py` | Calculates the rule-based risk indicator and recommendation |
| `train_model.py` | Prepares CFPB rows, trains/evaluates Linear SVM, saves artifacts |
| `train_sentiment.py` | Trains sentiment model from the custom CSV or NLTK Twitter Samples |
| `api/main.py` | FastAPI health, analysis, dashboard, feedback, and category-retraining routes |
| `frontend/src/main.jsx` | React analyzer, analytics, navigation, and API interactions |
| `frontend/src/palette.css` | Shared light/dark theme and dashboard palette |
| `tests/test_pipeline.py` | Focused checks for preprocessing, priority, routing, sentiment, risk, and recommendations |

---

## 10. Limitations and Future Work

> This is a working academic prototype, not a production customer-support system. The most important limitation is that the sentiment model uses general Twitter data instead of complaint-specific labels. Priority, department mapping, risk score, and historical dashboard signals are rules and heuristics rather than separately validated predictive models.
>
> The model covers three complaint categories in its current saved form. Results depend on the quality, representativeness, and labeling of the training data. Category confidence is not a calibrated probability. The application also does not include authentication, rate limiting, or production-grade privacy controls.
>
> Future improvements include collecting a reviewed complaint-sentiment dataset, training and validating a dedicated priority model, expanding category coverage, calibrating confidence, monitoring data drift, and adding access control and privacy protections before any public deployment.

---

## 11. Conclusion

> To conclude, Complaint Intelligence demonstrates an end-to-end NLP workflow for turning free-form complaint text into structured triage information. It combines preprocessing, TF-IDF, Linear SVM classification, a separate sentiment baseline, transparent priority and routing rules, a FastAPI service, and a React application.
>
> The project’s main strengths are its clear workflow, modular implementation, measurable evaluation, and explainable outputs. Its recommendations are intended to help a human reviewer work faster and more consistently, while final decisions remain with the reviewer. Thank you. I am ready for your questions.

---

## Viva Questions and Suggested Answers

### 1. Why did you choose this project?

Customer complaints contain important information, but manual classification and routing can be slow and inconsistent. This project applies NLP to automate the first triage step and demonstrate a practical use of machine learning.

### 2. Why is NLP required?

The input is free-form human language. NLP provides a way to clean and represent that text so a machine-learning model can identify useful patterns.

### 3. Why use TF-IDF?

TF-IDF is a lightweight, interpretable way to convert text into numerical features. It emphasizes terms that are informative for a document while reducing the effect of common terms. Unigrams and bigrams capture both words and short phrases.

### 4. Why use Linear SVM?

Linear SVM works well with high-dimensional sparse TF-IDF vectors, is relatively efficient, and performed best by macro F1 in the saved model comparison. The project evaluated it against Logistic Regression and Naive Bayes.

### 5. Why not choose only by accuracy?

Accuracy can hide poor performance on smaller categories. Macro precision, recall, and F1 give each category equal weight, so they help reveal whether the model performs reasonably across all classes.

### 6. What does `class_weight="balanced"` do?

It adjusts the training penalty for classes based on their frequency, helping reduce the bias toward more frequent categories.

### 7. What is data leakage, and how do you avoid it?

Data leakage happens when information from the test set influences training. The split is performed before fitting the TF-IDF vectorizer; the vectorizer is fit only on training text and then applied to test text.

### 8. Is the category confidence a probability?

No. Linear SVM produces decision scores rather than calibrated class probabilities. The application converts the decision margin into a confidence-like indicator for display, but it should not be interpreted as a true probability.

### 9. Why are you using Twitter data for sentiment?

It provides a readily available labeled baseline for demonstrating the sentiment-training workflow. However, Twitter language differs from complaint narratives, so the current model should be improved using reviewed, complaint-specific sentiment labels.

### 10. Can the current sentiment model predict neutral?

The saved Twitter model was trained on positive and negative labels. The keyword fallback can return neutral when neither positive nor negative terms are detected, and the training script can accept a three-class complaint dataset that includes neutral examples.

### 11. How does priority work?

The priority module checks for predefined urgency terms. High-priority matches take precedence, then medium-priority matches; if neither set matches, priority is low. It is transparent, but it is a heuristic and may miss context or negation.

### 12. How is the risk score calculated?

The implementation starts with points based on priority—20 for LOW, 50 for MEDIUM, and 80 for HIGH—adds a sentiment adjustment, adds up to 10 points based on lower category confidence, and caps the result at 100. Levels are LOW below 40, MEDIUM from 40 to 69, and HIGH at 70 or above. This is an explainable project indicator, not a clinically or financially validated risk score.

### 13. Does collecting feedback retrain the classifier automatically?

No. The API appends feedback to `data/feedback.jsonl`. It can be reviewed and curated for future training, but there is no automatic learning from each feedback submission.

### 14. What happens if the model files are unavailable?

The health endpoint reports model readiness. Category prediction is marked unavailable if the category model artifacts are missing. Sentiment can fall back to keyword indicators. The application can still start, but its category results require the saved model files.

### 15. Why separate React and FastAPI?

React provides the user-facing dashboard, while FastAPI exposes the Python NLP workflow through a structured HTTP API. This separation keeps interface concerns separate from model inference and allows the backend to serve the frontend consistently.

### 16. What is the purpose of the confusion matrix?

It counts predictions by actual and predicted category. It helps identify which classes are correctly classified and which pairs are commonly confused.

### 17. How can the model support more categories?

Add representative, reviewed complaint examples for the new categories, verify label consistency, retrain the classifier, evaluate per-class metrics and the confusion matrix, then update department mappings if needed.

### 18. Is the project production-ready?

No. It is an academic prototype. Production use would require authentication, authorization, rate limiting, secure data retention, privacy review, monitoring, robust validation, and domain-specific model evaluation.

### 19. What is the difference between training and inference?

Training learns model parameters from labeled examples and saves the classifier and vectorizer. Inference loads those saved artifacts and predicts labels for new complaints without retraining.

### 20. What is the main future improvement?

The highest-impact modeling improvement is a representative, human-reviewed complaint sentiment dataset, followed by domain validation and a dedicated priority model. Security and privacy hardening are also required before deployment with real customer data.

### 21. Are the analytics sentiment and priority charts model predictions?

No. The historical dashboard summaries are computed from keyword rules over the CSV so the overview is fast and easy to explain. Individual complaint analysis uses the sentiment model when available, while priority remains rule-based. The dashboard should not be described as running model inference over every stored complaint.

---

## Quick Reference Card

- **Category model:** TF-IDF + LinearSVC
- **Sentiment model:** TF-IDF + Logistic Regression; NLTK Twitter Samples baseline
- **Priority:** HIGH / MEDIUM / LOW keyword rules
- **Saved category labels:** Credit Reporting or Other Personal Consumer Reports, Debt collection, Mortgage
- **Category split:** Stratified 75/25, random seed 42
- **Category metrics:** 96.32% accuracy, 93.29% macro F1
- **Sentiment metrics:** 75.00% accuracy, 74.97% macro F1
- **API:** `api.main:app`, default local port 8000
- **React UI:** Vite, default local port 5173; use the URL Vite prints
- **Dataset columns:** `Consumer complaint narrative`, `Product`
- **Custom sentiment columns:** `text`, `sentiment`
- **Remember:** sentiment baseline and rule-based risk/priority outputs require human review
