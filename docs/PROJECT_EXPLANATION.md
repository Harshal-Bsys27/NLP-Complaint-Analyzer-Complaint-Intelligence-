# Project Explanation

## What problem are we solving?

This project solves the problem of manually handling large numbers of customer complaints. Customer support teams receive many messages every day. It is difficult to read every complaint, find the correct issue type, estimate urgency, and route the complaint to the right team.

The system helps by analyzing complaint text automatically and producing useful labels.

## Why do we need NLP?

Complaint text is written in natural language. It contains spelling differences, informal wording, repeated phrases, and different ways of describing the same problem. NLP helps convert this messy text into structured information that a machine can understand.

## What dataset is used?

The project is based on consumer complaint data from the Consumer Financial Protection Bureau (CFPB). The complaint narratives are used as text input and the product category is used as the target label.

In a real project, the dataset is stored as a CSV file. The notebook originally expected a file named complaints.csv.

## What preprocessing do we use?

The preprocessing pipeline includes:

- converting text to lowercase
- removing punctuation and digits
- removing stop words
- lemmatization to reduce words to their base form
- removing very short tokens and confidential-style repeated x patterns
- cleaning whitespace

This helps reduce noise and keeps the model focused on meaningful words.

## Why TF-IDF?

TF-IDF turns text into numbers. It measures how important a word is in a complaint and also how common it is across the whole dataset. This helps the classifier learn which words matter for each complaint category.

Using unigrams and bigrams gives the model both single-word and phrase-level information, which is useful in complaints such as "charged twice" or "account blocked".

## Why this ML model?

The final project keeps the academic classical ML approach. A Logistic Regression model is used because it is:

- easy to explain
- fast to train
- lightweight
- suitable for a college mini-project
- compatible with TF-IDF features

The project also preserves the idea of comparing multiple models during evaluation.

## How sentiment works

The project uses a separately trained TF-IDF + Logistic Regression sentiment classifier when the saved sentiment artifacts are available. It is trained on the labeled NLTK Twitter Samples corpus. The complaint analyzer also keeps a transparent keyword indicator layer: words such as "charged", "fraud", "blocked", "error", and "refund" are displayed as supporting evidence.

This is not a large transformer model, but it is lightweight, explainable, and appropriate for an academic project. Because the sentiment training corpus is general social text rather than complaint text, its score should be reported as a baseline and improved later with complaint-specific labels.

## How priority works

Priority is estimated using a rule-based NLP layer. The system checks for terms such as:

- blocked
- unauthorized
- fraud
- security
- payment
- refund
- duplicate

If those urgent signals are found, the complaint is marked HIGH priority. Otherwise, it may be MEDIUM or LOW.

This approach is transparent, explainable, and easy to discuss in a viva.

## How department recommendation works

The system maps a predicted complaint category to a support department. For example:

- Billing / Payment -> Billing & Payments
- Technical issue -> Technical Support
- Shipping issue -> Delivery & Shipping
- Account issue -> Account Support

This part is simple and easy to explain since it is based on the predicted label.

## How the UI works

The primary interface is a React application built with Vite. It sends complaint-analysis and dashboard requests to the FastAPI backend. The analyzer displays category, sentiment, priority, department, confidence, evidence terms, risk, and the recommended next action. The analytics page presents saved model metrics, model comparisons, filtered complaint summaries, and a confusion matrix.

## What happens when a user enters a complaint?

The flow is:

1. The complaint text is entered in the React UI and submitted to FastAPI.
2. The text is cleaned and normalized.
3. The text is transformed using TF-IDF.
4. The saved model predicts the category.
5. Sentiment is evaluated.
6. Priority is estimated from urgency keywords.
7. Department is recommended from the predicted category.
8. FastAPI returns a structured JSON response and the React UI displays the results.

## What are the evaluation results?

The evaluation metrics come from the actual trained model when the dataset is available. The project reports:

- Accuracy
- Precision
- Recall
- F1-score
- Classification report
- Confusion matrix

These metrics determine which model is best for the task.

## Limitations

- The real CFPB dataset is not included in this repository by default.
- Sentiment is lightweight and not a full production-grade sentiment engine.
- Priority is rule-based and should be described transparently.
- The project is designed for academic demonstration rather than deployment.

## Future improvements

- Add a labeled sentiment dataset for better sentiment performance
- Train a dedicated priority model on historical complaint data
- Improve category mapping and department routing
- Add more dashboard charts and model comparison plots
- Expand documentation for a stronger viva presentation

## Viva-style questions and answers

### Q1: Why is NLP needed in this project?
A: Because customer complaints are written in natural human language, and the system needs to understand and classify them automatically.

### Q2: What is preprocessing?
A: It is the process of cleaning text before machine learning, such as lowercasing, removing punctuation, stop words, and lemmatizing words.

### Q3: What is TF-IDF?
A: It converts text into numeric values based on word importance in each complaint and across the dataset.

### Q4: Why use a classifier?
A: Because the model learns patterns from labeled examples and then predicts the category for new complaints.

### Q5: What is sentiment analysis?
A: It identifies whether the complaint is positive, negative, or neutral based on language cues.

### Q6: What is priority estimation?
A: It estimates how urgent the complaint is based on indicators like fraud, blocked account, payment issues, or security concerns.

### Q7: Why is a simple model suitable here?
A: Because the goal is an academic NLP mini-project that is explainable, lightweight, and easy to present.

### Q8: What is a confusion matrix?
A: It shows how many complaints were correctly or incorrectly classified in each category.

### Q9: Why are precision, recall, and F1-score important?
A: Because accuracy alone may be misleading if classes are imbalanced. These metrics give a better view of model performance.

### Q10: Why is the project not using a large LLM?
A: Because the aim is to keep the solution explainable, academic, and suitable for a college NLP project without unnecessary complexity.
