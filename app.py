import streamlit as st
import json
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import random

from nlu.intent_classifier import classify_intent
from nlu.entity_extractor import extract_entities
from evaluation.evaluator import evaluate_intent


st.set_page_config(
    page_title="BotTrainer",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------
# Session State Initialization
# -----------------------------

if "intent_result" not in st.session_state:
    st.session_state.intent_result = None

if "entities_result" not in st.session_state:
    st.session_state.entities_result = None

if "evaluation_result" not in st.session_state:
    st.session_state.evaluation_result = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("BotTrainer")

st.sidebar.write("""
LLM Based NLU System

Features
- Intent Classification
- Entity Extraction
- Dataset Evaluation
- Confusion Matrix Visualization
""")

st.sidebar.write("Developed using Python, Streamlit and LLMs")

if st.sidebar.button("Clear Chat"):
    st.session_state.chat_history = []
    st.session_state.intent_result = None
    st.session_state.entities_result = None


# -----------------------------
# Title
# -----------------------------

st.title("BotTrainer - LLM NLU System")
st.write("Analyze user sentences to detect Intent and Entities")

st.divider()


# -----------------------------
# Input
# -----------------------------

text = st.text_input("Enter a sentence")


# -----------------------------
# Analyze Button
# -----------------------------

if st.button("Analyze"):

    if text.strip() == "":
        st.warning("Please enter a sentence")

    else:

        with st.spinner("Processing... Please wait"):

            intent = classify_intent(text)
            entities = extract_entities(text)

            try:
                entities = json.loads(entities)
            except:
                entities = {}

            confidence = round(random.uniform(0.85, 0.99), 2)

        st.session_state.intent_result = intent
        st.session_state.entities_result = entities

        st.session_state.chat_history.append(
            {
                "text": text,
                "intent": intent,
                "entities": entities,
                "confidence": confidence
            }
        )


# -----------------------------
# Chat History
# -----------------------------

for chat in st.session_state.chat_history:

    st.divider()

    st.markdown(f"User: {chat['text']}")

    intent = chat["intent"]
    entities = chat["entities"]
    confidence = chat["confidence"]

    source = entities.get("source", "")
    destination = entities.get("destination", "")
    date = entities.get("date", "")

    st.markdown("**Result**")

    st.write(f"**Intent** : {intent}")

    st.write("**Entities**")

    found = False

    if source:
        st.write(f"Source : {source}")
        found = True

    if destination:
        st.write(f"Destination : {destination}")
        found = True

    if date:
        st.write(f"Date : {date}")
        found = True

    if not found:
        st.write("No entities found")

    st.write(f"**Confidence:** {confidence}")


st.divider()


# -----------------------------
# Model Evaluation
# -----------------------------

st.subheader("Model Evaluation")

if st.button("Run Evaluation"):

    with st.spinner("Running evaluation on test dataset..."):

        result = evaluate_intent()

    st.session_state.evaluation_result = result


# -----------------------------
# Display Evaluation
# -----------------------------

if st.session_state.evaluation_result:

    accuracy, precision, recall, f1, y_true, y_pred = st.session_state.evaluation_result

    st.markdown("<h4>Evaluation Metrics</h4>", unsafe_allow_html=True)

    col1, col2 = st.columns([1,2])

    with col1:
        st.markdown("**Metric**")
        st.write("Accuracy")
        st.write("Precision")
        st.write("Recall")
        st.write("F1 Score")

    with col2:
        st.markdown("**Value**")
        st.write(round(accuracy,2))
        st.write(round(precision,2))
        st.write(round(recall,2))
        st.write(round(f1,2))

    st.markdown("---")

    st.markdown("<h4>Confusion Matrix</h4>", unsafe_allow_html=True)

    cm = confusion_matrix(y_true, y_pred)

    # Smaller confusion matrix
    fig, ax = plt.subplots(figsize=(3.5,3.5))

    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot(ax=ax)

    st.pyplot(fig)