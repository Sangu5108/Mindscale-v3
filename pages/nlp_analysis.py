import uuid
import streamlit as st
from nlp_engine.selection_service import select_session_questions
from nlp_engine.component import nlp_keystroke_assessment
from nlp_engine.nlp_service import analyze_text
from nlp_engine.keystroke_analytics import process_keystrokes
from nlp_engine.scoring import calculate_behavioral_score, calculate_session_risk
from database.db import save_nlp_response_analysis, save_nlp_session_summary, log_question_presentation

def render():
    """Render the Enhanced NLP Analysis Wizard."""
    if st.session_state.get("journey_active", False):
        st.markdown("<div style='text-align: center; color: #64748b; font-weight: 700; font-size: 0.9rem; letter-spacing: 0.1em; text-transform: uppercase;'>Step 2 of 5</div>", unsafe_allow_html=True)
        st.progress(0.4)
        st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("<h1>🧠 Journal Analysis</h1>", unsafe_allow_html=True)
        st.markdown("<p style='color: #64748b;'>We measure emotional risk through your shared reflections and typing patterns.</p>", unsafe_allow_html=True)
    with col2:
        if not st.session_state.get("journey_active", False):
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("Next Step: Emotion ➡️", type="primary", use_container_width=True, key="nlp_next_top"):
                st.session_state.current_page = "Voice Analysis"
                st.rerun()
    st.markdown("---")

    user_id = st.session_state.get("user_id")
    if not user_id:
        st.info("Please log in to take the NLP assessment.")
        return

    # Initialize NLP session
    if "nlp_session_active" not in st.session_state:
        st.session_state.nlp_session_active = False
        st.session_state.nlp_session_id = None
        st.session_state.nlp_questions = []

    if not st.session_state.nlp_session_active:
        st.markdown("""
        ### Instructions
        1. You will be asked **5 reflective questions** across different categories.
        2. Please share your thoughts naturally and in detail (at least 2-3 sentences per question).
        3. We analyze **what** you write and **how** you type to understand your state of mind.
        4. Estimated time: **4-5 minutes**.
        """)
        
        if st.button("🚀 Start Assessment"):
            session_id = str(uuid.uuid4())
            questions = select_session_questions(user_id, session_id)
            
            st.session_state.nlp_session_id = session_id
            st.session_state.nlp_questions = questions
            st.session_state.nlp_session_active = True
            
            # Log that these questions were shown
            log_question_presentation(user_id, session_id, [q['id'] for q in questions])
            st.rerun()
        return

    # Wizard Mode
    st.info("⚠️ Please do not refresh the page until the assessment is complete.")
    
    # Render the custom component
    results = nlp_keystroke_assessment(st.session_state.nlp_questions, key="nlp_wizard")
    
    if results:
        with st.spinner("Analyzing behavioral patterns..."):
            session_id = st.session_state.nlp_session_id
            question_analyses = []
            
            for res in results:
                q_id = res['question_id']
                text = res['text']
                events = res['events']
                
                # 1. NLP Analysis
                nlp_metrics = analyze_text(text)
                
                # 2. Keystroke Analytics
                ks_metrics = process_keystrokes(events)
                
                # 3. Behavioral Stress Score (Per Question)
                behav_score = calculate_behavioral_score(
                    nlp_metrics['sentiment_score'],
                    ks_metrics['hesitation_ratio'],
                    ks_metrics['correction_ratio'],
                    ks_metrics['avg_speed']
                )
                
                # Prepare combined data for storage
                q_data = {
                    'user_id': user_id,
                    'session_id': session_id,
                    'question_id': q_id,
                    'response_text': text,
                    'behavioral_score': behav_score,
                    'keystroke_score': float(ks_metrics['hesitation_ratio'] * 100), # Simple proxy
                    **nlp_metrics
                }
                
                save_nlp_response_analysis(q_data)
                question_analyses.append(q_data)
            
            # 4. Session Level Aggregation
            session_summary = calculate_session_risk(question_analyses)
            session_summary['user_id'] = user_id
            session_summary['session_id'] = session_id
            
            save_nlp_session_summary(session_summary)
            
            # Trigger MCI Update
            from utils.scoring_service import calculate_and_save_mci
            calculate_and_save_mci(user_id)
            
            # Store in session for immediate feedback
            st.session_state.last_nlp_risk = session_summary['emotional_risk_index']
            st.session_state.nlp_session_active = False
            
            st.balloons()
            st.success("✅ Assessment complete! Your emotional risk index has been updated.")
            
            # Show summary
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Avg Sentiment", f"{session_summary['avg_sentiment']}")
            with col2:
                st.metric("Keystroke Stress", f"{session_summary['avg_keystroke_stress']}%")
            with col3:
                st.metric("Emotional Risk Index", f"{session_summary['emotional_risk_index']}%")
            
            st.markdown("### 📝 Detailed Breakdown")
            for i, q_data in enumerate(question_analyses):
                # Find the question text from current session questions
                q_text = next((q['text'] for q in st.session_state.nlp_questions if q['id'] == q_data['question_id']), "Question")
                
                with st.expander(f"Response {i+1}: {q_data['sentiment_label'].upper()}"):
                    st.write(f"**Question:** {q_text}")
                    st.write(f"**Your Answer:** {q_data['response_text']}")
                    
                    inner_col1, inner_col2 = st.columns(2)
                    with inner_col1:
                        st.write(f"**Sentiment Label:** {q_data['sentiment_label'].capitalize()}")
                        st.write(f"**Sentiment Score:** {q_data['sentiment_score']}")
                    with inner_col2:
                        st.write(f"**Keystroke Stress:** {q_data['keystroke_score']:.1f}%")
                        st.write(f"**Word Count:** {q_data['word_count']}")

            
            st.markdown("<br>", unsafe_allow_html=True)
            button_label = "Next Step: Voice & Emotion ➡️" if st.session_state.get("journey_active", False) else "Continue to Voice Analysis ➡️"
            if st.button(button_label, type="primary", use_container_width=True):
                st.session_state.current_page = "Voice Analysis"
                st.rerun()

    # Reset option (Sidebar)
    if st.sidebar.button("🗑️ Reset NLP Assessment"):
        st.session_state.nlp_session_active = False
        st.rerun()

