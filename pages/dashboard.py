"""
MindGuard AI - Dashboard Page

Clean, modern overview of the user's mental wellness scores.
Shows the final combined score, grade, and historical trends from SQLite.
"""

import pandas as pd
import plotly.express as px
import streamlit as st

from database.db import get_user_scores
from utils.scoring import combine_scores


def _get_latest_module_scores_from_session() -> dict:
    """Read latest scores for each module from session_state (default 50 if missing)."""
    return {
        "emotion": float(st.session_state.get("emotion_score", 50)),
        "questionnaire": float(st.session_state.get("questionnaire_score", 50)),
        "nlp": float(st.session_state.get("nlp_score", 50)),
        "voice": float(st.session_state.get("voice_score", 50)),
    }


def _load_scores_from_db(user_id: int) -> pd.DataFrame:
    """Fetch all scores for the current user from SQLite as a DataFrame."""
    rows = get_user_scores(user_id)
    if not rows:
        return pd.DataFrame(columns=["created_at", "score_type", "score_value"])
    df = pd.DataFrame(rows)
    # Ensure consistent column types
    if "created_at" in df.columns:
        df["created_at"] = pd.to_datetime(df["created_at"])
    return df


def render():
    """Render the dashboard page."""
    st.markdown("# 📊 Dashboard")
    st.markdown("A unified view of your recent MindGuard AI scores.")
    st.markdown("---")

    # Latest scores from the current session
    latest = _get_latest_module_scores_from_session()
    combined = combine_scores(
        emotion_score=latest["emotion"],
        questionnaire_score=latest["questionnaire"],
        nlp_score=latest["nlp"],
        voice_score=latest["voice"],
    )
    final_score = combined["final_score"]
    grade = combined["grade"]

    # Top summary row
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Final Wellness Score", f"{final_score}/100", f"Grade {grade}")
    with col2:
        st.metric("Overall Grade", grade, "Weights 0.3 / 0.2 / 0.3 / 0.2")
    with col3:
        st.metric("Modules used", sum(v != 50 for v in latest.values()), "of 4")

    # Latest per-module scores
    st.markdown("### Latest module scores")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("Emotion", f"{int(round(latest['emotion']))}/100")
    with c2:
        st.metric("Questionnaire", f"{int(round(latest['questionnaire']))}/100")
    with c3:
        st.metric("NLP", f"{int(round(latest['nlp']))}/100")
    with c4:
        st.metric("Voice", f"{int(round(latest['voice']))}/100")

    user_id = st.session_state.get("user_id")

    st.markdown("---")
    st.markdown("### Score history")

    if not user_id:
        st.info("Login to see your historical scores and trends.")
        return

    df_scores = _load_scores_from_db(user_id)
    if df_scores.empty:
        st.info("No historical scores found yet. Use the modules to generate some data.")
        return

    # Overall score history graph (all score types)
    with st.container():
        st.markdown("#### All scores over time")
        fig_all = px.line(
            df_scores,
            x="created_at",
            y="score_value",
            color="score_type",
            markers=True,
            labels={
                "created_at": "Time",
                "score_value": "Score",
                "score_type": "Type",
            },
        )
        fig_all.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=30, b=10),
            legend_title_text="",
        )
        st.plotly_chart(fig_all, use_container_width=True)

    # Emotion & questionnaire specific history
    st.markdown("### Emotion and questionnaire history")
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("#### Emotion history")
        df_emotion = df_scores[df_scores["score_type"] == "emotion"]
        if df_emotion.empty:
            st.caption("No emotion scores yet.")
        else:
            fig_emotion = px.line(
                df_emotion,
                x="created_at",
                y="score_value",
                markers=True,
                labels={"created_at": "Time", "score_value": "Emotion score"},
            )
            fig_emotion.update_layout(
                height=260,
                margin=dict(l=10, r=10, t=30, b=10),
                showlegend=False,
            )
            st.plotly_chart(fig_emotion, use_container_width=True)

    with col_right:
        st.markdown("#### Questionnaire history")
        df_q = df_scores[df_scores["score_type"] == "daily_checkin"]
        if df_q.empty:
            st.caption("No questionnaire scores yet.")
        else:
            fig_q = px.line(
                df_q,
                x="created_at",
                y="score_value",
                markers=True,
                labels={"created_at": "Time", "score_value": "Questionnaire score"},
            )
            fig_q.update_layout(
                height=260,
                margin=dict(l=10, r=10, t=30, b=10),
                showlegend=False,
            )
            st.plotly_chart(fig_q, use_container_width=True)

    st.markdown("---")
    st.caption(
        "Dashboard combines your latest module scores into a single wellness score and shows "
        "history from the local SQLite database (`mindguard.db`)."
    )
