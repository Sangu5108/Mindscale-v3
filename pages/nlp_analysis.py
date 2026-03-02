"""
MindGuard AI - NLP Analysis Page
Sentiment analysis of user text using TextBlob.
"""

import streamlit as st
from textblob import TextBlob


def analyze_sentiment(text: str) -> dict:
    """Analyze sentiment using TextBlob and return label, polarity, score, and risk."""
    blob = TextBlob(text)
    polarity = float(blob.sentiment.polarity)  # range [-1.0, 1.0]

    # Map polarity [-1, 1] to [0, 100]
    score = int(round((polarity + 1) / 2 * 100))

    if polarity > 0.2:
        label = "positive"
    elif polarity < -0.2:
        label = "negative"
    else:
        label = "neutral"

    # Simple risk mapping: higher score = lower risk
    if score >= 70:
        risk = "low"
    elif score >= 40:
        risk = "moderate"
    else:
        risk = "high"

    return {
        "polarity": polarity,
        "label": label,
        "score": score,
        "risk": risk,
    }


def render():
    """Render the NLP analysis page."""
    st.markdown("# 📝 NLP Analysis")
    st.markdown("Analyze your text for sentiment and a simple mental wellness score.")
    st.markdown("---")

    st.markdown("### Enter text")
    user_text = st.text_area(
        "Write about how you're feeling or what happened today:",
        height=200,
        placeholder="Type your thoughts here...",
    )

    analyze_clicked = st.button("Analyze sentiment")

    if not analyze_clicked:
        return

    if not user_text.strip():
        st.warning("Please enter some text to analyze.")
        return

    with st.spinner("Analyzing sentiment..."):
        result = analyze_sentiment(user_text)
    st.session_state.nlp_score = result["score"]
    user_id = st.session_state.get("user_id")
    if user_id:
        from database.db import save_score  # local import to avoid circulars
        save_score(user_id, "nlp", float(result["score"]))

    st.markdown("---")
    st.subheader("Results")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Sentiment", result["label"].capitalize())
    with col2:
        st.metric("Polarity", f"{result['polarity']:.2f}")
    with col3:
        st.metric("Mental Health Score", f"{result['score']}/100")

    st.markdown("### Risk level")
    if result["risk"] == "low":
        st.success("Low risk – your text sounds mostly positive or balanced.")
    elif result["risk"] == "moderate":
        st.warning("Moderate risk – your text contains some signs of stress or low mood.")
    else:
        st.error(
            "High risk – your text suggests significant distress. "
            "Consider reaching out to someone you trust or a professional."
        )

    st.caption("Note: This is a simple sentiment-based indicator and **not** a clinical diagnosis.")
