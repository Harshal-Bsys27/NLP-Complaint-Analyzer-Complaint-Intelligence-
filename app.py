from __future__ import annotations

import json
from datetime import datetime
from html import escape
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from src.classifier import load_model_bundle, predict_category
from src.department import recommend_department
from src.preprocessing import extract_keywords, preprocess_text
from src.priority import estimate_priority, get_priority_indicators
from src.sentiment import analyze_sentiment

st.set_page_config(
    page_title="Complaint Intelligence",
    page_icon="C",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
    :root { --ink:#f5f7f4; --muted:#9ca6a1; --line:rgba(235,243,237,.12); --mint:#b6f36b; --aqua:#85e4d1; --coral:#ff8e73; --page:#0d1312; }
    html, body, [class*="css"] { font-family:'Manrope', sans-serif; }
    .stApp { color:var(--ink); background:radial-gradient(circle at 82% 10%, rgba(75,119,95,.18), transparent 28%), var(--page); }
    .stApp::before { content:""; position:fixed; inset:0; pointer-events:none; opacity:.24; background-image:linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),linear-gradient(90deg,rgba(255,255,255,.025) 1px,transparent 1px); background-size:44px 44px; mask-image:linear-gradient(to bottom,black,transparent 80%); }
    [data-testid="stHeader"] { background:transparent; }
    [data-testid="stSidebar"] { background:#101817; border-right:1px solid var(--line); }
    [data-testid="stSidebar"] > div:first-child { padding:2rem 1.25rem; }
    .block-container { max-width:1240px; padding:3.5rem 3rem 5rem; }
    h1 { font-size:clamp(2.6rem,5vw,5.6rem) !important; line-height:.96 !important; font-weight:800 !important; max-width:760px; margin:1rem 0 !important; }
    .eyebrow, .mono, .side-kicker { font-family:'DM Mono',monospace; text-transform:uppercase; letter-spacing:.12em; font-size:.68rem; color:var(--mint); }
    .eyebrow { display:inline-flex; align-items:center; gap:.55rem; }
    .eyebrow::before { content:""; display:inline-block; width:26px; height:1px; background:var(--mint); }
    .hero-copy { color:var(--muted); max-width:610px; font-size:1.03rem; line-height:1.7; margin-bottom:2.4rem; }
    .side-brand { font-size:1.1rem; font-weight:800; color:var(--ink); margin-bottom:2.8rem; }
    .side-brand span { color:var(--mint); }
    .side-note { color:var(--muted); font-size:.79rem; line-height:1.65; margin-top:2rem; padding-top:1rem; border-top:1px solid var(--line); }
    div[data-testid="stTextArea"] textarea { background:rgba(17,24,23,.88); color:var(--ink); border:1px solid var(--line); border-radius:12px; min-height:180px; font-size:1.05rem; padding:1.1rem; }
    div[data-testid="stTextArea"] textarea:focus { border-color:var(--mint); box-shadow:0 0 0 1px var(--mint),0 0 28px rgba(182,243,107,.08); }
    div[data-testid="stButton"] button { background:var(--mint); color:#142016; border:0; border-radius:8px; padding:.8rem 1.35rem; font-weight:800; transition:transform .2s ease, box-shadow .2s ease; }
    div[data-testid="stButton"] button:hover { transform:translateY(-2px); box-shadow:0 10px 28px rgba(182,243,107,.18); background:#cafb8a; }
    .input-label { color:var(--ink); font-size:.82rem; font-weight:700; margin:.4rem 0 .5rem; }
    .result-wrap { animation:rise-in .65s cubic-bezier(.2,.8,.2,1) both; margin-top:2.5rem; }
    .result-bar { display:flex; align-items:center; justify-content:space-between; border-top:1px solid var(--line); border-bottom:1px solid var(--line); padding:.85rem 0; margin-bottom:1rem; }
    .live { color:var(--mint); font-family:'DM Mono',monospace; font-size:.68rem; text-transform:uppercase; letter-spacing:.1em; }
    .live::before { content:""; display:inline-block; width:7px; height:7px; border-radius:50%; background:var(--mint); margin-right:.5rem; box-shadow:0 0 0 5px rgba(182,243,107,.12); animation:blink 1.8s ease-in-out infinite; }
    .result-card { background:linear-gradient(145deg,rgba(31,43,40,.9),rgba(16,23,22,.9)); border:1px solid var(--line); border-radius:12px; padding:1.25rem; min-height:128px; animation:card-in .55s cubic-bezier(.2,.8,.2,1) both; }
    .result-card .label { color:var(--muted); font-family:'DM Mono',monospace; font-size:.65rem; text-transform:uppercase; letter-spacing:.1em; }
    .result-card .value { color:var(--ink); font-size:1.08rem; font-weight:800; margin-top:.8rem; line-height:1.3; }
    .result-card.priority { border-color:rgba(255,142,115,.5); } .result-card.priority .value { color:var(--coral); } .result-card.sentiment .value { color:var(--aqua); }
    .analysis-panel { background:rgba(16,23,22,.72); border:1px solid var(--line); border-radius:12px; padding:1.4rem; margin-top:1.1rem; animation:rise-in .65s .28s both; }
    .analysis-title { display:flex; justify-content:space-between; align-items:center; margin-bottom:1rem; font-weight:800; }
    .analysis-title span { color:var(--mint); font-family:'DM Mono',monospace; font-size:.65rem; font-weight:400; }
    .analysis-row { border-top:1px solid var(--line); padding:.95rem 0; color:var(--muted); line-height:1.6; font-size:.88rem; }
    .analysis-row b { color:var(--ink); font-weight:600; }
    [data-testid="stMetric"] { background:rgba(20,28,27,.78); border:1px solid var(--line); border-radius:10px; padding:1rem; }
    [data-testid="stMetricLabel"] { color:var(--muted); } [data-testid="stMetricValue"] { color:var(--mint); }
    @keyframes rise-in { from { opacity:0; transform:translateY(18px); } to { opacity:1; transform:translateY(0); } }
    @keyframes card-in { from { opacity:0; transform:translateY(22px) scale(.98); } to { opacity:1; transform:translateY(0) scale(1); } }
    @keyframes blink { 50% { opacity:.4; } }
    @media (max-width:800px) { .block-container { padding:2.5rem 1.2rem 4rem; } h1 { font-size:3rem !important; } }
    </style>
    """,
    unsafe_allow_html=True,
)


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
    data_path = Path("data/complaints.csv")
    using_demo = not data_path.exists()
    if using_demo:
        data = load_demo_dataset()
    else:
        source = pd.read_csv(data_path)
        text_column = "Consumer complaint narrative"
        category_column = "Product"
        data = source.dropna(subset=[text_column, category_column]).rename(
            columns={text_column: "complaint", category_column: "category"}
        )
        data["sentiment"] = data["complaint"].apply(lambda text: analyze_sentiment(text)["label"])
        data["priority"] = data["complaint"].apply(estimate_priority)

    st.markdown('<div class="eyebrow">Signal overview / 02</div>', unsafe_allow_html=True)
    st.header("Complaint pulse")
    st.caption("A compact view of the signals available in the current analysis workspace.")
    if using_demo:
        st.info("Demo dataset active. Add data/complaints.csv to see analytics from your real dataset.")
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

    model_status = "TRAINED MODEL"
    model_note = "Prediction generated by the saved TF-IDF classifier."
    try:
        load_model_bundle()
        category, confidence = predict_category(text)
    except FileNotFoundError:
        category = "Unavailable"
        confidence = 0.0
        model_status = "DEMO MODE"
        model_note = "Train the classifier to enable real category predictions."
    except Exception:
        category = "Unavailable"
        confidence = 0.0
        model_status = "MODEL ERROR"
        model_note = "The saved model could not be loaded."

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
        "model_status": model_status,
        "model_note": model_note,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }


st.sidebar.markdown('<div class="side-brand">COMPLAINT<span>\u00b7</span>INTELLIGENCE</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="side-kicker">Workspace</div>', unsafe_allow_html=True)
menu = st.sidebar.radio("Navigation", ["Home / Analyzer", "Dashboard"], label_visibility="collapsed")
st.sidebar.markdown('<div class="side-note">A focused NLP workspace for turning unstructured customer language into an actionable support signal.</div>', unsafe_allow_html=True)

if "history" not in st.session_state:
    st.session_state.history = []

if menu == "Home / Analyzer":
    st.markdown('<div class="eyebrow">NLP operations / 01</div>', unsafe_allow_html=True)
    st.title("Make every complaint actionable.")
    st.markdown('<div class="hero-copy">A calm, intelligent triage layer for support teams. Understand what happened, how urgent it is, and where it needs to go next.</div>', unsafe_allow_html=True)
    samples = {
        "Billing issue": "I was charged twice for my order and nobody has processed my refund.",
        "Account security": "My account was blocked and I can see an unauthorized transaction.",
        "Delivery delay": "My package is late and the tracking information has not updated.",
        "Technical problem": "The mobile app crashes whenever I try to open my account settings.",
    }
    sample_choice = st.selectbox("Quick start", ["Write your own complaint"] + list(samples), label_visibility="collapsed")
    default_text = samples.get(sample_choice, "")
    st.markdown('<div class="input-label">Complaint narrative</div>', unsafe_allow_html=True)
    complaint = st.text_area("Complaint narrative", value=default_text, height=180, label_visibility="collapsed", placeholder="Tell us what happened. For example: I was charged twice for my order and nobody has processed my refund.")

    if st.button("Analyze Complaint"):
        try:
            with st.status("Running NLP analysis...", expanded=False) as status:
                st.write("Cleaning and normalizing complaint text")
                st.write("Extracting TF-IDF and language signals")
                st.write("Preparing support recommendation")
            result = analyze_single_text(complaint)
            st.session_state.history.insert(0, {"complaint": complaint, **result})
            st.session_state.history = st.session_state.history[:8]
            st.markdown('<div class="result-wrap"><div class="result-bar"><span class="mono">Signal report / fresh analysis</span><span class="live">Analysis complete</span></div>', unsafe_allow_html=True)
            if result["model_status"] != "TRAINED MODEL":
                st.warning(f'{result["model_status"]}: {result["model_note"]}')
            st.markdown('<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><div class="label">Complaint category</div><div class="value">{result["category"]}</div></div><div class="result-card sentiment"><div class="label">Sentiment</div><div class="value">{result["sentiment"]["label"]}</div></div><div class="result-card priority"><div class="label">Priority</div><div class="value">{result["priority"]}</div></div><div class="result-card"><div class="label">Recommended team</div><div class="value">{result["department"]}</div></div></div>', unsafe_allow_html=True)

            if result["confidence"] > 0:
                st.markdown(f'<div class="mono" style="margin:1.2rem 0 .35rem">Model confidence &nbsp; {result["confidence"] * 100:.2f}%</div><div style="height:5px;background:#26332f;border-radius:5px;overflow:hidden"><div style="height:100%;width:{result["confidence"] * 100:.2f}%;background:var(--mint);border-radius:5px"></div></div>', unsafe_allow_html=True)

            st.markdown(f'<div class="analysis-panel"><div class="analysis-title">NLP analysis <span>interpretable output</span></div><div class="analysis-row"><b>Processed text</b><br>{escape(result["processed_text"] or "No valid words after preprocessing.")}</div><div class="analysis-row"><b>Important terms</b><br>{escape(", ".join(result["keywords"]) if result["keywords"] else "No strong keywords detected.")}</div><div class="analysis-row"><b>Sentiment signal</b><br>{result["sentiment"]["label"]} with score {result["sentiment"]["score"]}</div><div class="analysis-row"><b>Priority indicators</b><br>{escape(", ".join(result["priority_terms"]) if result["priority_terms"] else "No strong priority indicators found.")}</div></div></div>', unsafe_allow_html=True)
            report = json.dumps(result, indent=2)
            st.download_button("Download analysis report", report, file_name="complaint-analysis.json", mime="application/json")

        except ValueError as exc:
            st.warning(str(exc))
        except Exception as exc:
            st.error(f"Unable to analyze complaint. Please check the input and try again. Details: {exc}")
else:
    show_dashboard()

if menu == "Home / Analyzer" and st.session_state.history:
    st.markdown('<div class="eyebrow" style="margin-top:3rem">Recent signals / 03</div>', unsafe_allow_html=True)
    st.subheader("Analysis history")
    history_frame = pd.DataFrame([
        {"Time": item["created_at"], "Complaint": item["complaint"][:72], "Category": item["category"], "Priority": item["priority"], "Sentiment": item["sentiment"]["label"]}
        for item in st.session_state.history
    ])
    st.dataframe(history_frame, use_container_width=True, hide_index=True)
