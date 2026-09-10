# Intelligent Customer Complaint Analyzer

## Mini Project Report


Vishnu Waman Thakur Charitable Trust’s

VIVA INSTITUTE OF TECHNOLOGY

Shirgaon, Virar (East), Dist: Palghar-401305, Maharashtra

Website: www.viva-technology.org


Academic Year: 2026-27

Name: ____________________________   Roll No: ____________

Subject: ____________________________

Branch: ____________________  Division: ________  Batch: ____________

Examination Seat No: ____________________________________________


---

# VIVA INSTITUTE OF TECHNOLOGY

Shirgaon, Virar (East), Dist: Palghar-401305, Maharashtra

Website: www.viva-technology.org

Academic Year 2026-27

## CERTIFICATE

This is to certify that Mr./Ms. ______________________________________

Roll No. _______ Exam Seat No. ___________ Branch ______________________
Semester _____ Academic Year _____________ has completed Term work
(Practicals/Tutorials/Assignments/Test) in Subject ____________________ as per the
syllabus prescribed by the University of Mumbai successfully.


_____________________________________
Faculty


Mini Project on

# INTELLIGENT CUSTOMER COMPLAINT ANALYZER

Submitted in partial fulfillment of the requirements of the degree of

Bachelor of Engineering
in Computer Science and Engineering (AI & ML) Department

Submitted by

Student Name (01)

Under the guidance of:

Guide Name


Department of Computer Science and Engineering (AI & ML)
Viva Institute of Technology
At Shirgaon, Virar (East), Tal. Vasai, Dist. Palghar – 401305

2026-27

---

# Table of Contents

1. Introduction
2. Motivation
3. Features
4. Objective
5. Resources Used
6. Algorithm
7. Flowchart
8. Source Code
9. Output
10. Conclusion

---

# 1. Introduction

## 1.1 Background

Customer complaints are an important source of information for organizations because they describe problems faced by customers while using a product or service. A complaint may be related to billing, payment, credit reporting, debt collection, mortgage services, account access, delivery, technical support, or poor service quality. These complaints are generally submitted as free-form text through emails, websites, support forms, review platforms, and call-centre records.

## 1.2 Need for the Project

When the number of complaints is small, employees can read and classify them manually. However, manual processing becomes slow and inconsistent when an organization receives hundreds or thousands of complaints. Different employees may assign different categories to similar complaints, urgent complaints may not be identified quickly, and complaints may be forwarded to the wrong department. These problems increase response time and can reduce customer satisfaction.

## 1.3 Proposed System

The Intelligent Customer Complaint Analyzer is an NLP-based mini project designed to automate the first stage of complaint handling. The system accepts a customer complaint as input and analyzes the language used in that complaint. It predicts the complaint category, identifies the sentiment, estimates the priority, and recommends a suitable department for further handling.

## 1.4 Technical Overview

The system uses Natural Language Processing and classical machine learning methods. The complaint text is cleaned and normalized before it is converted into numerical features using Term Frequency-Inverse Document Frequency (TF-IDF). A Linear Support Vector Classifier is then used for complaint category prediction. A Logistic Regression model is used for sentiment analysis when the saved sentiment model is available. Priority is estimated using transparent urgency rules, and department recommendation is based on the predicted category.

## 1.5 Application Context

The project contains a Streamlit interface for simple academic demonstration and a React + FastAPI interface for a more complete dashboard experience. The system is explainable because it can show important evidence terms, category confidence, sentiment information, and the rule-based reason for priority assignment. Therefore, the project demonstrates both the theoretical concepts of NLP and their practical use in customer support automation.

## 1.6 Current Project Dataset

The main categories used in the current implementation are Credit Reporting or Other Personal Consumer Reports, Debt Collection, and Mortgage. The category model was trained on consumer complaint data and achieved an accuracy of 96.32% with a macro F1-score of 93.29% during evaluation. The project is intended for academic learning and decision support; the final result should still be verified by a human support employee before taking action.

---

# 2. Motivation

## 2.1 Business and User Need

The main motivation for this project is the increasing volume of customer complaints received by organizations. Customers expect their complaints to be understood correctly and forwarded to the appropriate department without unnecessary delay. In a manual process, a support employee must read each complaint, understand its meaning, decide its category, judge its urgency, and assign it to a responsible team. This process consumes time and may lead to human errors.

## 2.2 Benefits of Automation

An automated complaint analyzer can support the employee by providing an initial and consistent analysis. For example, a complaint containing terms related to an incorrect credit report can be sent towards a credit reporting team. A complaint describing repeated collection calls can be associated with the debt collection department. A complaint mentioning an urgent financial loss or account problem can receive a higher priority for review.

## 2.3 Practical Requirements

The project is motivated by the following practical requirements:

1. **Faster complaint classification:** The system can process the complaint immediately instead of waiting for manual categorization.
2. **Consistent routing:** Similar complaints can receive similar category and department recommendations.
3. **Early identification of negative feedback:** Sentiment analysis helps identify complaints that express strong dissatisfaction.
4. **Prioritization of important cases:** Urgency-related words can be used to highlight complaints that may require quicker attention.
5. **Reduced manual workload:** Support staff can spend more time resolving complaints instead of repeatedly sorting them.
6. **Improved analytics:** Structured categories make it easier to count complaints, compare departments, and identify common problem areas.
7. **Academic application of NLP:** The project provides practical experience with preprocessing, TF-IDF, supervised learning, model evaluation, APIs, and user interfaces.

## 2.4 Explainability and Human Verification

The project is also motivated by the need for an explainable solution. A complex model may produce a prediction without clearly showing why the prediction was made. This project uses TF-IDF features, a linear classifier, evidence terms, and transparent priority rules so that the output can be discussed during a viva and reviewed by a human operator.

## 2.5 Role of the System

The system does not attempt to replace customer support employees. Its purpose is to act as an intelligent first-level assistant. The final responsibility for communication, investigation, and complaint resolution remains with the organization and its support staff.

---

# 3. Features

## 3.1 NLP and Machine Learning Features

The Intelligent Customer Complaint Analyzer provides the following features:

1. **Complaint category classification:** The system classifies complaint text into categories such as Credit Reporting or Other Personal Consumer Reports, Debt Collection, and Mortgage.
2. **Text preprocessing:** Input text is cleaned using lowercasing, URL removal, punctuation removal, whitespace normalization, stop-word removal, token filtering, and lemmatization.
3. **TF-IDF feature extraction:** The system converts words and two-word phrases into numerical features that can be processed by the machine learning model.
4. **Sentiment analysis:** The system identifies the emotional tone of a complaint and provides a sentiment label using the saved sentiment model when available.
5. **Fallback sentiment detection:** If the sentiment model is unavailable, a transparent keyword-based method provides a basic sentiment indication instead of stopping the application.
6. **Priority estimation:** The system assigns Low, Medium, or High priority by checking urgency-related terms and complaint conditions.
7. **Department recommendation:** The predicted category is mapped to a suitable department so that the complaint can be routed more efficiently.
8. **Confidence information:** The classifier provides model-related confidence information to help users understand the strength of the prediction.
9. **Evidence terms:** Important words and phrases related to the predicted category are displayed to make the result more explainable.

## 3.2 User Interaction and Dashboard Features

10. **Interactive complaint analysis:** Users can enter complaint text and immediately view the complete analysis through the application interface.
11. **Dashboard analytics:** The React dashboard provides summary information, category filters, search, complaint records, and visual analytics.
12. **API support:** FastAPI endpoints allow external interfaces to request health status, complaint analysis, dashboard data, and supported retraining operations.

## 3.3 Reliability and Extensibility Features

13. **Model persistence:** Trained vectorizers, classifiers, and evaluation metrics are saved as model artifacts so that the application can load them without retraining every time.
14. **Export and review support:** Dashboard results can be reviewed and exported for further analysis or reporting.
15. **Modular design:** Preprocessing, classification, sentiment, priority, department mapping, API, and frontend components are separated for easier testing and future improvement.

## 3.4 Feature Summary

These features make the project useful as both an academic demonstration and a prototype for automated complaint triage. The recommendations are intended to assist support employees, while final decisions remain subject to human verification.

---

# 4. Objective

## 4.1 Primary Objective

The primary objective of the Intelligent Customer Complaint Analyzer is to develop an automated and explainable NLP system that can understand customer complaint text and convert it into useful support information.

## 4.2 Specific Objectives

The specific objectives of the project are:

1. To collect and use customer complaint narratives for text analysis.
2. To clean complaint text by removing URLs, punctuation, unnecessary spaces, stop words, and other noisy information.
3. To apply tokenization and lemmatization so that related words can be represented more consistently.
4. To convert complaint text into numerical TF-IDF features containing useful words and word combinations.
5. To classify complaints into meaningful categories using a supervised machine learning model.
6. To identify the sentiment or emotional tone of the complaint using a sentiment classifier.
7. To estimate the urgency of a complaint as Low, Medium, or High using understandable priority rules.
8. To recommend an appropriate department based on the predicted complaint category.
9. To provide confidence and evidence information so that users can understand the prediction.
10. To display the analysis through an interactive Streamlit application and a React + FastAPI dashboard.
11. To evaluate the category and sentiment models using accuracy, precision, recall, F1-score, and confusion matrix analysis.
12. To create a modular implementation that can be retrained and extended with improved datasets in the future.

## 4.3 Expected Outcome

The project also aims to demonstrate the complete machine learning workflow: data preparation, feature extraction, model training, model persistence, inference, API development, frontend integration, testing, and documentation. The expected outcome is a working prototype that can assist with complaint triage while remaining understandable and suitable for academic evaluation.

---

# 5. Resources Used

## 5.1 Hardware Resources

The project can be developed and executed on a normal personal computer or laptop. The required hardware resources are:

- A computer with a modern Intel or AMD processor.
- Minimum 4 GB RAM; 8 GB or more is recommended for comfortable dataset processing.
- Sufficient storage for the Python environment, project files, model artifacts, and dataset.
- Keyboard and display for entering complaints and viewing dashboard results.
- Internet connection for downloading Python packages, NLTK resources, and frontend dependencies during setup.

## 5.2 Software Resources

The software resources used in the project are:

| Resource | Use in the Project |
|---|---|
| Python 3.12 | Main programming language for NLP, machine learning, APIs, and testing. |
| Visual Studio Code | Development environment used to edit, run, and manage the project. |
| Windows OS | Operating system used for development and local execution. |
| Virtual environment | Separates project dependencies from the global Python installation. |
| Git and GitHub | Source-code version control and repository management. |
| Node.js and npm | Required to install and run the React/Vite frontend. |
| Web browser | Used to access the Streamlit, FastAPI, and React applications. |

## 5.3 Python Libraries and Frameworks

- **Pandas:** Used to load CSV files, clean tabular data, filter records, and prepare datasets.
- **NumPy:** Used for numerical operations required by the machine learning workflow.
- **NLTK:** Used for stop words, lemmatization, text processing support, and the baseline sentiment corpus.
- **scikit-learn:** Used for TF-IDF vectorization, Linear SVC, Logistic Regression, train-test splitting, and evaluation metrics.
- **Joblib:** Used to save and load trained models and vectorizers.
- **Streamlit:** Used to build the simple interactive academic application.
- **FastAPI:** Used to expose health, analysis, dashboard, and retraining API endpoints.
- **Uvicorn:** Used as the local ASGI server for running the FastAPI application.
- **React:** Used to develop the interactive frontend dashboard.
- **Vite:** Used as the frontend build tool and development server.

## 5.4 Data Resources

The main data resource is the Consumer Financial Protection Bureau consumer complaint dataset. It contains complaint narratives and category information. The current local dataset contains approximately 50,502 records and three selected complaint categories. The project also uses the NLTK Twitter Samples corpus as a baseline source for general positive and negative sentiment training.

The sentiment corpus is useful for demonstrating the model pipeline, but it is not a perfect representation of customer complaints. Complaint-specific sentiment labels would provide a better training resource for future improvement. Raw or private data should be handled carefully and should not be committed to a public repository without proper privacy checks.

---

# 6. Algorithm

## 6.1 Algorithm Overview

The complaint analysis algorithm is divided into data preparation, prediction, and result generation stages.

## 6.2 Step 1: Accept Input

The system accepts a customer complaint as a text string from the Streamlit interface, React dashboard, or API request. The input must contain meaningful complaint text so that the models can identify useful language patterns.

## 6.3 Step 2: Preprocess the Text

The raw complaint is converted into a consistent form. The preprocessing stage converts all characters to lowercase, removes URLs, punctuation, and unnecessary symbols, normalizes whitespace, removes English stop words, removes very short tokens, and applies lemmatization. Repeated redaction characters and other known noise are also reduced where appropriate.

## 6.4 Step 3: Convert Text into TF-IDF Features

The cleaned complaint is passed to the saved TF-IDF vectorizer. The vectorizer represents both individual words and two-word phrases. The current category configuration uses up to 10,000 features, unigrams and bigrams, and a minimum document frequency of two. The output is a sparse numerical vector.

## 6.5 Step 4: Predict Complaint Category

The TF-IDF vector is passed to the saved Linear SVC model. The model compares the input vector with patterns learned from the training data and predicts one of the available complaint categories. The decision scores are also used to estimate the relative confidence of the prediction.

## 6.6 Step 5: Analyze Sentiment

The complaint is passed through the sentiment preprocessing and vectorization process. When the saved sentiment model is available, Logistic Regression predicts the sentiment label and confidence. If the model artifacts are unavailable, the system uses a fallback keyword-based method so that the application can still provide a basic sentiment indication.

## 6.7 Step 6: Estimate Priority

The priority module checks the complaint for urgency-related words and expressions. Words related to fraud, threats, loss of money, legal action, account blockage, repeated failure, or immediate harm can increase the priority. The output is assigned as Low, Medium, or High. This component is rule-based and therefore easy to explain, although it can be improved later using labelled priority data.

## 6.8 Step 7: Recommend Department

The predicted category is matched with a department mapping. For example, credit reporting complaints can be routed to the credit reporting or records team, debt collection complaints can be routed to collections support, and mortgage complaints can be routed to the mortgage or lending team.

## 6.9 Step 8: Prepare Final Output

The system combines category, sentiment, priority, department, confidence, processed text, and evidence terms into a structured response. The response is displayed to the user and can also be used by the dashboard for analytics and filtering.

## 6.10 Pseudocode

```text
START
    Read complaint text
    Clean and normalize complaint text
    Convert cleaned text into TF-IDF features
    Predict complaint category using the trained classifier
    Predict sentiment using the saved sentiment model
    If sentiment model is unavailable, use fallback indicators
    Calculate priority using urgency rules
    Map category to the recommended department
    Collect confidence and evidence terms
    Display the complete analysis
END
```

---

# 7. Flowchart

## 7.1 Process Flowchart

The following flowchart represents the complete processing sequence used by the Intelligent Customer Complaint Analyzer.

```mermaid
flowchart TD
    A([Start]) --> B[Enter Customer Complaint]
    B --> C{Is Complaint Text Valid?}
    C -- No --> D[Display Input Validation Message]
    D --> B
    C -- Yes --> E[Clean and Normalize Text]
    E --> F[Remove Noise and Apply Lemmatization]
    F --> G[Transform Text Using TF-IDF]
    G --> H[Predict Complaint Category]
    G --> I[Predict Sentiment]
    H --> J[Extract Evidence Terms and Confidence]
    H --> K[Map Category to Department]
    I --> L[Determine Sentiment Label]
    J --> M[Estimate Priority Using Rules]
    K --> N[Create Structured Analysis]
    L --> N
    M --> N
    N --> O[Display Result in Application]
    O --> P[Show Dashboard Analytics or Export Result]
    P --> Q([End])
```

## 7.2 Explanation of the Flowchart

1. **Start:** The application begins when a user opens the complaint analyzer.
2. **Enter Complaint:** The user enters a complaint through the application or sends it through the API.
3. **Validation:** The system checks whether the text is present and long enough for analysis. Empty input is rejected with a helpful message.
4. **Preprocessing:** The text is cleaned so that spelling format, punctuation, URLs, and common words do not create unnecessary variation.
5. **Feature Extraction:** TF-IDF converts the cleaned language into a numerical representation.
6. **Prediction:** The category and sentiment models analyze the feature representation.
7. **Priority and Department:** The priority rules and category mapping create operational recommendations.
8. **Structured Result:** All outputs are combined into one response object.
9. **Display and Analytics:** The result is shown to the user and may contribute to dashboard summaries, filtering, or export.
10. **End:** The analysis process is complete and the user can enter another complaint.

---

# 8. Source Code

## 8.1 Source Code Organization

The source code is divided into separate modules so that each responsibility can be developed, tested, and explained independently. The main files used in the project are:

| File or Folder | Purpose |
|---|---|
| `app.py` | Runs the Streamlit interface for complaint analysis. |
| `api/main.py` | Provides FastAPI endpoints for health checks, analysis, dashboard data, and retraining. |
| `src/preprocessing.py` | Cleans, normalizes, tokenizes, and lemmatizes complaint text. |
| `src/classifier.py` | Loads the category model, predicts complaint classes, and extracts evidence terms. |
| `src/sentiment.py` | Loads the sentiment model and returns sentiment and confidence information. |
| `src/priority.py` | Estimates complaint urgency using transparent keyword rules. |
| `src/department.py` | Maps complaint categories to recommended departments. |
| `train_model.py` | Trains and evaluates the complaint category classifier. |
| `train_sentiment.py` | Trains and saves the sentiment analysis model. |
| `models/` | Stores trained models, vectorizers, and evaluation metrics. |
| `tests/` | Contains automated tests for the main processing pipeline. |

## 8.2 Text Preprocessing Code

The preprocessing module ensures that training text and user input are handled in the same way. It converts text to lowercase, removes unnecessary characters and URLs, removes stop words, and applies lemmatization. Consistent preprocessing is important because the model can only work correctly when prediction text uses the same format as training text.

```python
def preprocess_text(text):
    text = str(text).lower()
    text = re.sub(r"http\\S+|www\\S+", " ", text)
    text = re.sub(r"[^a-zA-Z\\s]", " ", text)
    tokens = word_tokenize(text)
    tokens = [
        lemmatizer.lemmatize(token)
        for token in tokens
        if token not in stop_words and len(token) > 1
    ]
    return " ".join(tokens)
```

## 8.3 Category Classification Code

The classifier loads the saved TF-IDF vectorizer and Linear SVC model. The cleaned complaint is transformed into the numerical representation expected by the model, and the trained classifier predicts the most suitable category.

```python
def predict_category(text):
    cleaned_text = preprocess_text(text)
    features = vectorizer.transform([cleaned_text])
    category = classifier.predict(features)[0]
    scores = classifier.decision_function(features)[0]
    confidence = calculate_confidence(scores)
    return category, confidence
```

## 8.4 Sentiment, Priority, and Department Code

The system combines model-based sentiment analysis with transparent rule-based processing. Sentiment is predicted using the saved Logistic Regression model when available. Priority is calculated using urgency indicators, and the predicted category is passed to the department mapping function.

```python
sentiment_result = analyze_sentiment(complaint_text)
priority_result = calculate_priority(complaint_text)
department_result = get_department(category)

result = {
    "category": category,
    "sentiment": sentiment_result["label"],
    "priority": priority_result["level"],
    "department": department_result,
    "confidence": confidence,
}
```

## 8.5 Training Code

During training, the dataset is divided into training and testing portions. The TF-IDF vectorizer learns the vocabulary from the training data, and the Linear SVC model learns the relationship between text features and complaint categories. After evaluation, the vectorizer, classifier, and metric files are saved in the `models/` directory.

```python
vectorizer = TfidfVectorizer(
    max_features=10000,
    ngram_range=(1, 2),
    min_df=2,
)

train_features = vectorizer.fit_transform(train_text)
test_features = vectorizer.transform(test_text)

classifier = LinearSVC(class_weight="balanced", max_iter=5000)
classifier.fit(train_features, train_labels)
predictions = classifier.predict(test_features)
```

## 8.6 API Endpoint Code

The FastAPI backend exposes the trained functionality to the React frontend. The analysis endpoint accepts complaint text and returns a JSON response containing the prediction results.

```python
@app.post("/api/analyze")
def analyze(request: AnalyzeRequest):
    return analyze_complaint(request.text)
```

## 8.7 Source Code Summary

The source code is organized into independent modules to make the application easy to understand, test, and maintain. The preprocessing module prepares complaint text, the classification module predicts the complaint category, and the sentiment module analyzes the emotional tone. The priority and department modules add operational recommendations to the machine learning output.

The training scripts are responsible for preparing the dataset, creating TF-IDF features, training the classifiers, evaluating their performance, and saving the trained artifacts. During application execution, the saved models are loaded and used for prediction without repeating the training process.

The FastAPI backend connects the machine learning modules with the frontend. It receives complaint text through an API request, passes it through the analysis pipeline, and returns the result in structured JSON format. The Streamlit and React interfaces display this result in a user-friendly form.

The major source-code modules are summarized below:

| Module | Function |
|---|---|
| Preprocessing | Cleans and normalizes complaint text. |
| Classification | Predicts complaint category and confidence. |
| Sentiment | Identifies the emotional tone of the complaint. |
| Priority | Estimates urgency using complaint indicators. |
| Department | Recommends the responsible department. |
| Training | Trains, evaluates, and saves machine learning models. |
| API | Provides backend services for the application. |
| Frontend | Displays complaint analysis and dashboard information. |

---

# 9. Output

## 9.1 Output Overview

The system produces a structured output that helps a support employee understand the complaint quickly. The output contains the following information:

## 9.2 Complaint Category

The category represents the main subject of the complaint. In the current trained model, the supported categories are:

- Credit Reporting or Other Personal Consumer Reports
- Debt Collection
- Mortgage

The category prediction is generated by the Linear SVC classifier trained on TF-IDF features.

## 9.3 Sentiment

The sentiment field represents the emotional tone detected in the complaint. A complaint can be identified as positive, negative, or neutral depending on the available sentiment model and its learned language patterns. Negative sentiment is common in complaint text, but the sentiment value still helps compare the intensity and tone of different records.

## 9.4 Priority

Priority indicates how urgently the complaint should be reviewed:

- **High:** The complaint contains strong urgency indicators such as fraud, financial loss, threats, legal escalation, account blockage, or repeated unresolved failure.
- **Medium:** The complaint describes a meaningful service problem that requires attention but does not show immediate danger or severe loss.
- **Low:** The complaint is informational, general, or does not contain strong urgency indicators.

## 9.5 Department Recommendation

The department recommendation is generated from the predicted category. It helps direct the complaint to a suitable team and reduces unnecessary forwarding between departments.

## 9.6 Confidence and Evidence

The system provides a confidence-related value and evidence terms where available. Evidence terms are important words or phrases that are associated with the predicted category. They do not replace human judgment, but they make the prediction easier to inspect and explain.

## 9.7 Example Output

For an input complaint such as:

> I have contacted the company several times because my credit report contains an incorrect entry, but the issue has still not been corrected.

The system may produce an output similar to:

| Field | Example Result |
|---|---|
| Category | Credit Reporting or Other Personal Consumer Reports |
| Sentiment | Negative |
| Priority | Medium |
| Recommended Department | Credit Reporting Support |
| Confidence | Model-generated confidence value |
| Evidence Terms | credit, report, incorrect, corrected |

The exact result depends on the saved model artifacts and the input text. The output is intended to support a human decision rather than make an automatic final decision.

## 9.8 User Interface Output

The Streamlit interface displays the analysis in a simple form suitable for demonstration. The React + FastAPI interface presents the same analysis through a premium dashboard with summary cards, category filters, search, analytics, recent complaint records, evidence terms, and export support. The API also provides health and dashboard endpoints so that the frontend and backend remain separate and reusable.

## 9.9 System Screenshots

The following screenshots demonstrate the working output of the Intelligent Customer Complaint Analyzer. Screenshots should be captured after starting the application and should show the complete browser window or application panel clearly. Personal information, private dataset values, terminal paths, and unnecessary browser tabs should not be visible in the screenshots.

### Figure 9.1: Complaint Analysis Input and Result

Insert a screenshot of the complaint analysis screen showing the entered complaint and the generated results. The screenshot should clearly show the complaint text, predicted category, sentiment, priority, recommended department, confidence value, and evidence terms.

**Placement:** Place this screenshot immediately after Section 9.8 as the first output screenshot.

*Insert Screenshot 1 here: Streamlit or React complaint analysis result screen.*

### Figure 9.2: Main Dashboard

Insert a screenshot of the React dashboard showing the main interface. The screenshot should include the navigation bar, summary cards, category information, complaint search or filter controls, and the recent complaint records section.

**Placement:** Place this screenshot below Figure 9.1 in the System Screenshots subsection.

*Insert Screenshot 2 here: React + FastAPI dashboard overview.*

### Figure 9.3: Analytics and Visualization

Insert a screenshot of the analytics portion of the dashboard showing category distribution, sentiment information, performance metrics, or the confusion matrix. This screenshot should demonstrate that the system supports analysis beyond a single complaint prediction.

**Placement:** Place this screenshot below Figure 9.2 as the final screenshot in the Output section.

*Insert Screenshot 3 here: Dashboard analytics, metrics, or confusion matrix.*

These figures provide visual evidence that the application accepts complaint text, processes it through the NLP pipeline, and displays the resulting classification and analytics in a usable interface.

---

# 10. Conclusion

## 10.1 Project Summary

The Intelligent Customer Complaint Analyzer demonstrates how Natural Language Processing and classical machine learning can be applied to a practical customer service problem. The system accepts unstructured complaint text and converts it into useful information such as category, sentiment, priority, department recommendation, confidence, and evidence terms.

## 10.2 Technical Achievement

The project follows a complete NLP workflow. It begins with data preparation and text preprocessing, continues with TF-IDF feature extraction and supervised classification, and ends with model inference and user-facing result presentation. The use of a Linear SVC classifier provides strong category classification performance while keeping the model efficient and explainable. The sentiment component adds emotional information, and the priority and department modules make the prediction more useful for complaint routing.

## 10.3 Results and Limitations

The current category model achieved 96.32% accuracy and a 93.29% macro F1-score on the local evaluation data. This shows that the model can identify patterns in the selected complaint categories effectively. The sentiment model is a baseline and should be improved with a complaint-specific labelled dataset because general social-media sentiment does not perfectly represent customer service language.

## 10.4 Application Value

The project also shows the importance of presenting machine learning results through a usable interface. The Streamlit application provides a simple academic demonstration, while the React + FastAPI dashboard provides analytics, search, filtering, and a more professional user experience. Automated tests and API checks further support the reliability of the implementation.

## 10.5 Future Improvement

There are several possible improvements, including complaint-specific sentiment training, a validated priority model, more categories, multilingual support, model versioning, secure database integration, authentication, and production monitoring. These improvements can make the system more suitable for real organizational use.

## 10.6 Final Conclusion

In conclusion, the project successfully meets its purpose as an academic NLP mini-project. It combines text preprocessing, machine learning, sentiment analysis, rule-based reasoning, API development, and frontend design into one complete application. It provides a clear foundation for understanding how AI can assist customer support teams in analyzing and routing large volumes of complaints.

---

_____________________________________
Student Signature

_____________________________________
Guide Signature

_____________________________________
HOD / Department Signature
