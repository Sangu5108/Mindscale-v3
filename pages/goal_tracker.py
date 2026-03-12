"""
MindScale AI - Goal Tracker & Daily Check-In
UI for tracking user goals and performing daily check-ins.
"""

import streamlit as st
import plotly.graph_objects as go
from utils.goal_service import check_daily_recorded, save_daily_goal, get_goal_metrics

def render_daily_checkin():
    """Renders the daily check-in UI."""
    st.markdown("## 🎯 Daily Goal Check-In")
    st.markdown("Taking less than 10 seconds to stay focused on your vision.")
    st.markdown("---")
    
    with st.form("daily_checkin_form"):
        # 1. Action
        goal_action = st.radio(
            "1️⃣ Did you work on your goal today?",
            options=["Yes", "Partially", "No"],
            horizontal=True
        )
        
        # 2. Activity
        goal_activity = st.text_input(
            "2️⃣ What did you do today related to your goal?",
            max_chars=150,
            placeholder="e.g., Practiced coding for 1 hour"
        )
        
        # 3. Effort
        effort_score = st.slider(
            "3️⃣ How much effort did you put toward your goal today?",
            min_value=1,
            max_value=10,
            value=5
        )
        
        submitted = st.form_submit_button("Submit Check-In")
        
        if submitted:
            if not goal_activity and goal_action != "No":
                st.warning("Please share a brief activity description.")
            else:
                user_id = st.session_state.user_id
                success = save_daily_goal(
                    user_id, 
                    goal_action.lower(), 
                    goal_activity, 
                    effort_score
                )
                if success:
                    # Trigger MCI Update
                    from utils.scoring_service import calculate_and_save_mci
                    calculate_and_save_mci(user_id)
                    
                    st.success("✨ Check-in complete! Let's make today great.")
                    st.session_state.daily_checkin_completed = True
                    st.rerun()
                else:
                    st.error("Failed to save your check-in. Please try again.")

def render():
    """Renders the independent Goal Tracker page (optional expansion)."""
    if st.session_state.get("journey_active", False):
        st.markdown("<div style='text-align: center; color: #64748b; font-weight: 700; font-size: 0.9rem; letter-spacing: 0.1em; text-transform: uppercase;'>Step 4 of 5</div>", unsafe_allow_html=True)
        st.progress(0.8)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("<h1>🚀 Goal Tracker</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748b;'>Manage and visualize your personal growth journey.</p>", unsafe_allow_html=True)
    with col2:
        if not st.session_state.get("journey_active", False):
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Next Step: Dashboard ➡️", type="primary", use_container_width=True, key="goal_next_top"):
                st.session_state.current_page = "Dashboard"
                st.rerun()
    st.markdown("---")
    
    user_id = st.session_state.get("user_id")
    if not user_id:
        st.info("Please log in to track your goals.")
        return
        
    metrics = get_goal_metrics(user_id)
    
    if not metrics:
        st.info("Start your first daily check-in to see your metrics here!")
        render_daily_checkin()
        return

    # Check if check-in is needed today
    if not check_daily_recorded(user_id):
        st.warning("You haven't completed your check-in for today!")
        render_daily_checkin()
    else:
        st.success("✅ Today's goal check-in is complete.")
        
    st.markdown("---")
    st.subheader("Current Focus")
    
    # We'll need a way to fetch the user's goals from the users table
    from database.db import get_connection
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT short_term_goal, long_term_goal FROM users WHERE id = ?", (user_id,))
    user_goals = cursor.fetchone()
    conn.close()
    
    if user_goals:
        c1, c2 = st.columns(2)
        with c1:
            st.info(f"**Short-term Goal (3-6m):**\n{user_goals['short_term_goal']}")
        with c2:
            st.success(f"**Long-term Goal (3-5y):**\n{user_goals['long_term_goal']}")
            
    # Visual Metrics using Plotly Rings
    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2 = st.columns(2)
    
    with m1:
        fig1 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=metrics['consistency'],
            title={'text': "Goal Consistency (%)"},
            gauge={
                'axis': {'range': [None, 100], 'visible': False},
                'bar': {'color': "#4F8BF9"},
                'bgcolor': "#e2e8f0",
                'borderwidth': 0,
            }
        ))
        fig1.update_layout(height=250, margin=dict(t=50, b=0, l=0, r=0), paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig1, use_container_width=True)
        
    with m2:
        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=metrics['avg_effort'],
            title={'text': "Avg Daily Effort (1-10)"},
            gauge={
                'axis': {'range': [None, 10], 'visible': False},
                'bar': {'color': "#8A6DF1"},
                'bgcolor': "#e2e8f0",
                'borderwidth': 0,
            }
        ))
        fig2.update_layout(height=250, margin=dict(t=50, b=0, l=0, r=0), paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("<br><br>", unsafe_allow_html=True)
    button_label = "Finish Journey ➡️" if st.session_state.get("journey_active", False) else "Return to Dashboard ➡️"
    if st.button(button_label, type="primary", use_container_width=True):
        if st.session_state.get("journey_active", False):
            st.balloons()
            st.toast("🎉 Journey Complete!")
        st.session_state.journey_active = False # End Journey
        st.session_state.current_page = "Dashboard"
        st.rerun()
