"""
MindScale AI - Main Application Entry Point
A modular Streamlit application for mental wellness.
"""

import streamlit as st

from auth.auth import init_session_state, render_login, logout_user
from pages import (
    dashboard,
    questionnaire,
    nlp_analysis,
    voice_analysis,
    chatbot,
    nearby_clinics,
    goal_tracker,
)

# Page configuration
st.set_page_config(
    page_title="MindScale AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a modern dark UI (applied globally)
st.markdown(
    """
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');

    /* Overall app background: Soft Light */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #F7F9FC !important;
        color: #1e293b !important;
        font-family: 'Nunito', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
    }

    /* Main content area padding */
    [data-testid="stAppViewContainer"] > .main {
        padding: 1rem 2rem;
    }
    
    /* Elevated rounded cards for standard blocks */
    [data-testid="stVerticalBlock"] {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.04);
        border: 1px solid #f1f5f9;
        margin-bottom: 1rem;
    }

    /* Sidebar styling: Clean white with subtle border */
    [data-testid="stSidebar"] {
        background: #ffffff !important;
        border-right: 1px solid #e2e8f0;
    }
    [data-testid="stSidebar"] * {
        color: #475569 !important;
    }
    [data-testid="stSidebar"] h2 {
        font-weight: 800;
        letter-spacing: 0.01em;
        color: #4F8BF9 !important; /* Calm Blue */
    }

    /* Primary Headers */
    h1, .main-header {
        font-size: 2.4rem !important;
        font-weight: 800 !important;
        color: #0f172a !important;
        letter-spacing: -0.02em;
        margin-bottom: 1rem !important;
    }
    h2, h3 {
        font-weight: 700 !important;
        color: #1e293b !important;
    }

    /* Buttons: Plump, soft shadows, vibrant */
    .stButton > button,
    div[data-testid="baseButton-secondary"] > button {
        border-radius: 999px !important;
        border: none !important;
        color: #ffffff !important;
        background: #4F8BF9 !important; /* Calm Blue */
        padding: 0.6rem 1.5rem !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 12px rgba(79, 139, 249, 0.25) !important;
        transition: all 0.2s ease !important;
        white-space: nowrap !important;
    }
    .stButton > button:hover,
    div[data-testid="baseButton-secondary"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 16px rgba(79, 139, 249, 0.35) !important;
        background: #3a75e0 !important;
    }
    
    /* Primary buttons (Next steps) get the Soft Purple */
    div[data-testid="baseButton-primary"] > button {
        background: #8A6DF1 !important; /* Soft Purple */
        box-shadow: 0 4px 12px rgba(138, 109, 241, 0.25) !important;
    }
    div[data-testid="baseButton-primary"] > button:hover {
        background: #7656e3 !important;
        box-shadow: 0 6px 16px rgba(138, 109, 241, 0.35) !important;
    }

    /* Outlined buttons (used for top nav) */
    .nav-button > button {
        background: transparent !important;
        color: #475569 !important;
        border: 2px solid #e2e8f0 !important;
        box-shadow: none !important;
    }
    .nav-button > button:hover {
        border-color: #4F8BF9 !important;
        color: #4F8BF9 !important;
        background: #f0f7ff !important;
        transform: none !important;
    }
    .nav-button-active > button {
        background: #4F8BF9 !important;
        color: #ffffff !important;
        border-color: #4F8BF9 !important;
    }

    /* Feature Cards (Clickable divs proxy) */
    .feature-card {
        background: #ffffff;
        border-radius: 16px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.03);
        border: 1px solid #f1f5f9;
        transition: all 0.2s ease;
        cursor: pointer;
        height: 100%;
    }
    .feature-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 25px rgba(79, 139, 249, 0.1);
        border-color: #e0e7ff;
    }
    .feature-card h3 {
        color: #4F8BF9;
        margin-bottom: 0.5rem;
        font-size: 1.2rem;
    }
    .feature-card p {
        color: #64748b;
        font-size: 0.9rem;
    }

    /* Inputs / text areas: Soft rounded */
    textarea, input, select {
        background-color: #ffffff !important;
        color: #1e293b !important;
        border-radius: 12px !important;
        border: 2px solid #e2e8f0 !important;
        padding: 0.8rem !important;
        transition: border-color 0.2s ease;
        box-shadow: 0 2px 5px rgba(0,0,0,0.02) !important;
    }
    textarea:focus, input:focus, select:focus {
        outline: none !important;
        border-color: #4F8BF9 !important;
        box-shadow: 0 0 0 3px rgba(79, 139, 249, 0.15) !important;
    }

    /* Metrics: Clean, large, elevated */
    [data-testid="stMetric"] {
        background: #ffffff;
        padding: 1.2rem;
        border-radius: 16px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.03);
        border: 1px solid #f1f5f9;
        text-align: center;
    }
    [data-testid="stMetric"] label {
        color: #64748b !important;
        font-size: 0.85rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        justify-content: center;
    }
    [data-testid="stMetric"] div {
        color: #0f172a !important;
        font-weight: 800 !important;
        font-size: 2rem !important;
        justify-content: center;
    }

    /* Progress Bars: Soft Purple */
    .stProgress > div > div > div > div {
        background-color: #8A6DF1 !important;
        border-radius: 999px !important;
    }
    .stProgress > div > div > div {
        background-color: #e2e8f0 !important;
        border-radius: 999px !important;
        height: 10px !important;
    }

    /* Info / warning alerts */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 2px 8px rgba(0,0,0,0.03);
    }
    
    /* Expander / Accordion */
    [data-testid="stExpander"] {
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        background: #ffffff;
        box-shadow: 0 2px 8px rgba(0,0,0,0.02);
    }

    /* Chat bubbles: Modern messaging app style */
    [data-testid="stChatMessage"]:has(> div[data-testid="stChatMessageContent-user"]) {
        background: #4F8BF9; /* User = Primary Blue */
        border-radius: 20px;
        border-bottom-right-radius: 4px;
        padding: 0.5rem 1rem;
        margin-left: max(2rem, 20%);
        box-shadow: 0 2px 5px rgba(79, 139, 249, 0.2);
    }
    [data-testid="stChatMessage"]:has(> div[data-testid="stChatMessageContent-user"]) * {
        color: #ffffff !important;
    }
    [data-testid="stChatMessage"]:has(> div[data-testid="stChatMessageContent-assistant"]) {
        background: #ffffff; /* Assistant = White */
        border-radius: 20px;
        border-bottom-left-radius: 4px;
        padding: 0.5rem 1rem;
        margin-right: max(2rem, 20%);
        border: 1px solid #e2e8f0;
        box-shadow: 0 2px 5px rgba(0,0,0,0.03);
    }
    [data-testid="stChatMessage"]:has(> div[data-testid="stChatMessageContent-assistant"]) * {
        color: #1e293b !important;
    }

    /* Remove default padding */
    .stSidebar > div:first-child {
        padding-top: 1rem;
    }
    hr {
        border-bottom: 1px solid #e2e8f0 !important;
        opacity: 1;
        margin: 1.5rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# Google Fit OAuth callback removed (Feature deprecated)


def render_sidebar():
    """Render navigation sidebar with page selection."""
    st.sidebar.markdown("## 🛡️ MindScale")
    st.sidebar.markdown("Your mental wellness companion.")
    st.sidebar.markdown("---")

    # Define pages for navigation
    pages = {
        "Dashboard": dashboard,
        "Assessments": questionnaire,
        "Journal Analysis": nlp_analysis,
        "Emotion/Voice": voice_analysis,
        "Goal Tracker": goal_tracker,
        "Chatbot Support": chatbot,
        "Nearby Clinics": nearby_clinics,
    }

    # Map raw session_state paths to sidebar labels if needed
    state_to_label = {
        "Dashboard": "Dashboard",
        "Questionnaire": "Assessments",
        "NLP Analysis": "Journal Analysis",
        "Voice Analysis": "Emotion/Voice",
        "Goal Tracker": "Goal Tracker",
        "Chatbot": "Chatbot Support",
        "Nearby Clinics": "Nearby Clinics",
    }
    
    # Init current_page if missing
    if "current_page" not in st.session_state:
        st.session_state.current_page = "Dashboard"

    current_label = state_to_label.get(st.session_state.current_page, "Dashboard")
    page_labels = list(pages.keys())

    # Sidebar navigation
    selected_label = st.sidebar.radio(
        "Menu",
        page_labels,
        index=page_labels.index(current_label) if current_label in page_labels else 0,
        label_visibility="collapsed"
    )

    # Reverse map label to internal state
    label_to_state = {v: k for k, v in state_to_label.items()}
    selected_state = label_to_state.get(selected_label, "Dashboard")
    
    # Only update state and rerun if the sidebar selection actually changed
    if selected_state != st.session_state.current_page:
        st.session_state.current_page = selected_state
        st.rerun()

    st.sidebar.markdown("---")

    # User info in sidebar (if logged in)
    if st.session_state.get("logged_in", False):
        st.sidebar.success(f"👤 {st.session_state.get('email', 'User')}")
        if st.sidebar.button("Logout"):
            logout_user()
            st.rerun()

    return pages[selected_label]


def main():
    """Main application logic."""
    # Initialize session state
    init_session_state()

    # Google Fit callback removed

    # Show login if not authenticated
    if not st.session_state.get("logged_in", False):
        render_login()
        return

    # Initialize global journey progress state if not present
    if "journey_active" not in st.session_state:
        st.session_state.journey_active = False

    # Top Navigation Bar
    st.markdown("""
        <div style='display: flex; gap: 0.5rem; justify-content: center; padding-bottom: 1rem; border-bottom: 1px solid #e2e8f0; margin-bottom: 1.5rem;'>
        </div>
    """, unsafe_allow_html=True)
    
    top_nav_cols = st.columns(5)
    nav_items = [
        ("🏠 Home", "Dashboard"), 
        ("📝 Assess", "Questionnaire"), 
        ("🧠 Journal", "NLP Analysis"), 
        ("🎯 Goals", "Goal Tracker"), 
        ("🤖 Chat", "Chatbot")
    ]
    
    for i, (label, target_page) in enumerate(nav_items):
        with top_nav_cols[i]:
            # Apply active class via streamlit container class hack or generic styling
            is_active = st.session_state.get("current_page") == target_page
            # We use markdown + st.button with custom keys
            if is_active:
                st.markdown(f"**{label}**", help="Current Page")
            else:
                if st.button(label, key=f"topnav_{i}", use_container_width=True):
                    st.session_state.journey_active = False # Break journey if explicitly navigating
                    st.session_state.current_page = target_page
                    st.rerun()

    # Render sidebar and get selected page module
    page_module = render_sidebar()

    # --- Daily Goal Check-In Trigger ---
    from utils.goal_service import check_daily_recorded
    from pages.goal_tracker import render_daily_checkin
    
    user_id = st.session_state.get("user_id")
    if user_id and not st.session_state.get("daily_checkin_completed", False):
        if not check_daily_recorded(user_id):
            render_daily_checkin()
            st.sidebar.warning("⏰ Daily Goal Check-In Pending")
            return # Stop here to show the check-in
        else:
            st.session_state.daily_checkin_completed = True

    # Render the selected page
    page_module.render()


if __name__ == "__main__":
    main()

