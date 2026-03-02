"""
MindGuard AI - Simple Daily Questionnaire Page

Collects a short daily check-in and converts answers into a 0–100 score.
Stores the result in SQLite and shows the final score.
"""

import json
import streamlit as st

from database.db import init_db, save_score, save_questionnaire_response


# Fixed questionnaire ID for storage
QUESTIONNAIRE_ID = "daily_checkin"


def _score_morning_status(answer: str) -> int:
    """Map morning status text to 0–100."""
    scale = [
        "awful",
        "very bad",
        "bad",
        "not great",
        "okay",
        "good",
        "very good",
        "excellent",
        "perfect",
    ]
    if answer not in scale:
        return 50
    idx = scale.index(answer)
    return int(round(idx * (100 / (len(scale) - 1))))


def _score_sleep_quality(answer: str) -> int:
    """Map sleep quality text to 0–100."""
    mapping = {
        "very poor": 10,
        "poor": 30,
        "average": 50,
        "good": 75,
        "excellent": 95,
    }
    return mapping.get(answer, 50)


def _score_current_emotion(answer: str) -> int:
    """Map current emotion to 0–100."""
    mapping = {
        "happy": 90,
        "calm": 80,
        "stressed": 45,
        "anxious": 40,
        "sad": 35,
        "angry": 30,
    }
    return mapping.get(answer, 50)


def calculate_questionnaire_score(responses: dict) -> int:
    """
    Calculate overall 0–100 score from responses dict:
    {
        "morning_status": "...",
        "sleep_quality": "...",
        "current_emotion": "...",
    }
    """
    m = _score_morning_status(responses["morning_status"])
    s = _score_sleep_quality(responses["sleep_quality"])
    e = _score_current_emotion(responses["current_emotion"])
    return int(round((m + s + e) / 3))


def render():
    """Render the simple daily questionnaire page."""
    init_db()

    st.markdown("# 📋 Daily Check-in")
    st.markdown("A short daily questionnaire to capture how you're doing right now.")
    st.markdown("---")

    with st.form("daily_questionnaire_form"):
        morning_status = st.selectbox(
            "1. Morning status",
            options=[
                "awful",
                "very bad",
                "bad",
                "not great",
                "okay",
                "good",
                "very good",
                "excellent",
                "perfect",
            ],
        )

        sleep_quality = st.selectbox(
            "2. Sleep quality (last night)",
            options=["very poor", "poor", "average", "good", "excellent"],
        )

        current_emotion = st.selectbox(
            "3. Current emotion",
            options=["happy", "calm", "stressed", "anxious", "sad", "angry"],
        )

        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    responses = {
        "morning_status": morning_status,
        "sleep_quality": sleep_quality,
        "current_emotion": current_emotion,
    }

    score = calculate_questionnaire_score(responses)
    st.session_state.questionnaire_score = score

    # Store in database if user is logged in
    user_id = st.session_state.get("user_id")
    if user_id:
        save_questionnaire_response(
            user_id=user_id,
            questionnaire_id=QUESTIONNAIRE_ID,
            responses=json.dumps(responses),
            total_score=score,
        )
        save_score(user_id, QUESTIONNAIRE_ID, float(score))

    st.markdown("---")
    st.subheader("Result")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Questionnaire Score", f"{score} / 100")
    with col2:
        if score >= 80:
            summary = "You're doing great today."
        elif score >= 60:
            summary = "You seem to be doing okay."
        elif score >= 40:
            summary = "You might be under some stress."
        else:
            summary = "You're having a tough time today."
        st.metric("Summary", summary)

    st.success("Your responses and score have been saved (if you're logged in).")
