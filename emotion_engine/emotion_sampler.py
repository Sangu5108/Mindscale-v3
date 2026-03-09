import time
import streamlit as st
from .camera_manager import CameraManager
from .emotion_model import EmotionModel
from database.db import save_emotion_log

class EmotionSampler:
    """Orchestrates passive emotion sampling during assessments."""
    
    def __init__(self, user_id):
        self.user_id = user_id
        self.camera = CameraManager()
        self.model = EmotionModel()
        
    def capture_baseline(self):
        """
        Capture frames for 10 seconds, sample every 2 seconds.
        Average and store as baseline in session_state.
        """
        if not self.camera.initialize_camera():
            return None
            
        frames = []
        start_time = time.time()
        st.write("⏱️ Capturing baseline emotion... Please look at the camera (10s)")
        
        # We can't really do an async busy loop in Streamlit perfectly without blocks
        # but for baseline we can do a controlled loop.
        progress_bar = st.progress(0)
        
        for i in range(5):
            frame = self.camera.get_frame()
            if frame is not None:
                frames.append(frame)
            time.sleep(2)
            progress_bar.progress((i + 1) * 20)
            
        baseline = self.model.get_average_emotions(frames)
        if baseline:
            st.session_state.baseline_emotion = baseline
            st.success("✅ Baseline captured.")
        else:
            st.warning("⚠️ Could not detect face during baseline capture.")
            
        return baseline

    def sample_now(self, question_id=None):
        """Capture one frame and analyze immediately."""
        frame = self.camera.get_frame()
        if frame is not None:
            probs = self.model.analyze_frame(frame)
            if probs:
                # Save to database immediately for persistence
                save_emotion_log(self.user_id, probs, question_id)
                
                # Also log in session state for real-time analysis
                if "emotion_log" not in st.session_state:
                    st.session_state.emotion_log = []
                
                log_entry = {
                    "question_id": question_id,
                    "timestamp": time.time(),
                    "emotion_probs": probs
                }
                st.session_state.emotion_log.append(log_entry)
                return probs
        return None

    def handle_periodic_sampling(self, current_question_id=None, high_risk=False):
        """
        Logic for periodic sampling.
        Normally every 5 seconds, high risk every 3 seconds for 15s.
        In Streamlit, this is tricky as it's not a persistent process.
        We'll use session_state to track the last sample time.
        """
        last_sample = st.session_state.get("last_emotion_sample_time", 0)
        current_time = time.time()
        
        interval = 3 if high_risk else 5
        
        if current_time - last_sample >= interval:
            probs = self.sample_now(current_question_id)
            if probs:
                st.session_state.last_emotion_sample_time = current_time
                return True
        return False
