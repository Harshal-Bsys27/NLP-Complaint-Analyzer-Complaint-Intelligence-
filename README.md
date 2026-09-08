# Intelligent Customer Complaint Analyzer

This project is an academic NLP mini-project for customer complaint analysis. It performs complaint classification, sentiment analysis, priority estimation, and department recommendation using classical NLP and machine learning techniques.

## Problem Statement

Organizations receive large numbers of complaints through support forms, emails, reviews, and other channels. Manually reading every complaint is time consuming and inconsistent. This project helps automate the first stage of complaint handling by analyzing the complaint text and assigning useful labels.

## Motivation

A complaint often contains critical information about billing, account access, product issues, delivery problems, or technical failures. A good NLP system can quickly route these complaints to the right team and help support staff prioritize urgent matters.

## Objectives

- Classify customer complaints into relevant categories
- Detect complaint sentiment
- Estimate complaint urgency
- Recommend the most appropriate department
- Provide a lightweight user interface for demonstration
- Keep the solution explainable for an academic viva

## Features

- Text cleaning and normalization
- Tokenization and lemmatization
- Stop-word removal
- TF-IDF vectorization with n-grams
- Complaint category classification
- Sentiment analysis using a lightweight explainable approach
- Rule-based priority estimation
- Department mapping based on category
- Streamlit user interface
- Evaluation metrics and simple analytics

## NLP Techniques

This project preserves academic NLP concepts, including:

- text cleaning
- tokenization
- stop-word removal
- lemmatization
- normalization
- TF-IDF
- n-grams
- text classification
- sentiment analysis
- evaluation using accuracy, precision, recall, F1-score, and confusion matrix

## System Architecture

The final application follows a simple pipeline:

1. User enters complaint text
2. Text is preprocessed
3. Complaint category is predicted using TF-IDF + classifier
4. Sentiment is estimated
5. Priority is assigned using keyword-based urgency rules
6. Department is recommended
7. Results are displayed in the interface

## Dataset

The original project is based on consumer complaint data from the Consumer Financial Protection Bureau (CFPB). The notebook references complaint narratives and product categories used for training and evaluation.

The dataset is not stored in this repository by default and must be added locally to run actual model training.

## Methodology

- Load complaint narratives and labels
- Clean complaint text
- Transform text using TF-IDF
- Split data into training and test sets
- Train and compare selected models
- Evaluate using standard metrics
- Save the trained vectorizer and classifier
- Load them in the Streamlit interface

## Model Comparison

The original notebook compared multiple classical models, including:

- Linear SVC
- Logistic Regression
- Naive Bayes
- Decision Tree
- KNN

This final implementation keeps the classical ML approach and uses a Logistic Regression model for the main application because it is simple, explainable, and suitable for an academic project.

## Results

The project does not hard-code performance numbers. All metrics are generated from actual training when a dataset is available.

The evaluation stage reports:

- Accuracy
- Precision
- Recall
- F1-score
- Classification report
- Confusion matrix

## Screenshots

Add screenshots of the running Streamlit app after local execution.

## Installation

1. Clone the repository.
2. Open the project folder in a terminal.
3. Create and activate a virtual environment if needed.
4. Install dependencies:

   pip install -r requirements.txt

5. If NLTK data is not present, the project will download it automatically when the code runs. You can also do this manually:

   python -c "import nltk; nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"

## How to Train

Run:

python train_model.py

This will:

- load the dataset
- clean complaint texts
- train the model
- evaluate performance
- save the trained model and vectorizer

To train the separate sentiment classifier:

   python train_sentiment.py

It uses the labeled NLTK Twitter Samples corpus with TF-IDF and Logistic Regression. The complaint analyzer uses this saved sentiment model when available and falls back to transparent keyword indicators if the sentiment artifacts are missing.

## How to Run the Application

Start the app with:

streamlit run app.py

Then open the local URL displayed in the terminal.

## Premium React + FastAPI Interface

For the advanced frontend, run the API and frontend in separate terminals.

API:

   .\\.venv\\Scripts\\Activate.ps1
   python -m uvicorn api.main:app --reload --port 8000

Frontend:

   cd frontend
   npm install
   npm run dev

Open `http://localhost:5173`. The React interface uses the same trained NLP model through FastAPI. See [DEPLOYMENT.md](DEPLOYMENT.md) for public hosting instructions.

## Project Structure

NLP_Complaint_Analyzer/
├── app.py
├── train_model.py
├── README.md
├── PROJECT_EXPLANATION.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── classifier.py
│   ├── department.py
│   ├── preprocessing.py
│   ├── priority.py
│   └── sentiment.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── plots/
├── notebooks/
├── tests/
├── LICENSE
├── .gitignore
└── ...

## Limitations

- The project is academic and not designed for production deployment.
- Sentiment is handled using a lightweight keyword-based method.
- Priority is a transparent rule-based layer rather than a validated scientific model.
- The full dataset is not included in the repository by default.
- Performance depends on dataset quality and label consistency.

## Future Scope

- Add a richer sentiment model with labeled data
- Train a dedicated priority model on historical complaints
- Improve department mapping logic
- Expand analytics and model comparison charts
- Add more robust documentation and project reporting

## References

- Consumer Financial Protection Bureau complaint data
- NLP and classical ML concepts from academic coursework
- TF-IDF and text classification source materials

This project is an academic NLP mini-project and is intended for learning, explanation, and demonstration rather than production deployment.

## Master Project Guide

For the complete current architecture, training workflow, model results, API reference, deployment process, testing checklist, limitations, viva notes, and future update protocol, see [MASTER_PROJECT_GUIDE.md](MASTER_PROJECT_GUIDE.md).
