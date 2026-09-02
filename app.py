from __future__ import annotations

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from src.classifier import predict_category
from src.department import recommend_department
from src.preprocessing import extract_keywords, preprocess_text
from src.priority import estimate_priority, get_priority_indicators
from src.sentiment import analyze_sentiment

st.set_page_config(page_title="Intelligent Customer Complaint Analyzer", layout="wide")


@st.cache_data
def load_demo_dataset():
    sample_data = [
        {
            "complaint": "I was charged twice for my order and my refund has not been processed.",
            "category": "Billing / Payment",
            "sentiment": "NEGATIVE",
            "priority": "HIGH"
        },
        {
            "complaint": "My card was blocked without notice and I suspect unauthorized activity.",
            "category": "Account Support",
            "sentiment": "NEGATIVE",
            "priority": "HIGH"
        },
        {
            "complaint": "My package was delayed for more than a week and I cannot track it.",
            "category": "Delivery & Shipping",
            "sentiment": "NEGATIVE",
            "priority": "MEDIUM"
        },
        {
            "complaint": "The app crashes every time I open my account settings.",
            "category": "Technical Support",
            "sentiment": "NEGATIVE",
            "priority": "MEDIUM"
        },
        {
            "complaint": "Thanks for resolving my issue quickly and the support team was helpful.",
            "category": "Product Support",
            "sentiment": "POSITIVE",
            "priority": "LOW"
        },
    ]
    return pd.DataFrame(sample_data)


def show_dashboard():
    data = load_demo_dataset()
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total complaints", len(data))
    col2.metric("Negative sentiment", int((data['sentiment'] == 'NEGATIVE').sum()))
    col3.metric("High priority", int((data['priority'] == 'HIGH').sum()))
    col4.metric("Categories", data['category'].nunique())

    fig, ax = plt.subplots(2, 2, figsize=(12, 8))
    sns.countplot(data=data, x='category', ax=ax[0, 0])
    ax[0, 0].set_title('Category Distribution')
    ax[0, 0].tick_params(axis='x', rotation=45)

    sns.countplot(data=data, x='sentiment', ax=ax[0, 1])
    ax[0, 1].set_title('Sentiment Distribution')

    sns.countplot(data=data, x='priority', ax=ax[1, 0])
    ax[1, 0].set_title('Priority Distribution')

    ax[1, 1].axis('off')
    st.pyplot(fig)


def analyze_single_text(text: str):
    if not text or not text.strip():
        raise ValueError("Please enter a complaint before analysis.")

    if len(text.strip()) < 5:
        raise ValueError("Complaint is too short for reliable classification.")

    cleaned = preprocess_text(text)
    keywords = extract_keywords(text, top_n=8)
    sentiment = analyze_sentiment(text)
    priority_terms, priority = get_priority_indicators(text)
    priority_label = estimate_priority(text)

    try:
        category, confidence = predict_category(text)
    except FileNotFoundError:
        category = "Billing / Payment"
        confidence = 0.0
    except Exception:
        category = "Billing / Payment"
        confidence = 0.0

    department = recommend_department(category)

    return {
        "processed_text": cleaned,
        "keywords": keywords,
        "sentiment": sentiment,
        "priority": priority_label,
        "priority_terms": priority_terms,
        "category": category,
        "confidence": confidence,
        "department": department,
    }


st.title("Intelligent Customer Complaint Analyzer")
st.caption("Academic NLP mini-project for customer complaint classification, sentiment analysis, and priority estimation.")

menu = st.sidebar.radio("Navigation", ["Home / Analyzer", "Dashboard"])

if menu == "Home / Analyzer":
    complaint = st.text_area("Enter customer complaint...", height=180, placeholder="Example: I was charged twice for my order and no one processed my refund.")

    if st.button("Analyze Complaint"):
        try:
            result = analyze_single_text(complaint)
            st.success("Analysis complete.")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Complaint Category", result["category"])
            col2.metric("Sentiment", result["sentiment"]["label"])
            col3.metric("Priority", result["priority"])
            col4.metric("Department", result["department"])

            if result["confidence"] > 0:
                st.metric("Confidence Score", f"{result['confidence'] * 100:.2f}%")

            st.subheader("NLP Analysis")
            st.write(f"Processed text: {result['processed_text'] or 'No valid words after preprocessing.'}")
            st.write(f"Important terms: {', '.join(result['keywords']) if result['keywords'] else 'No strong keywords detected.'}")
            st.write(f"Detected sentiment: {result['sentiment']['label']} (score {result['sentiment']['score']})")
            st.write(f"Priority indicators: {', '.join(result['priority_terms']) if result['priority_terms'] else 'No strong priority indicators found.'}")

        except ValueError as exc:
            st.warning(str(exc))
        except Exception as exc:
            st.error(f"Unable to analyze complaint. Please check the input and try again. Details: {exc}")
else:
    show_dashboard()
