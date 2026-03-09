import cv2
import streamlit as st
import time

class CameraManager:
    """Manages OpenCV VideoCapture and user consent."""
    
    def __init__(self):
        self.cap = None

    def request_consent(self):
        """Handle user consent with a checkbox."""
        st.info("💡 **Privacy Note**: Emotion sampling works entirely locally. We extract numeric probabilities only; no images or video are ever stored.")
        consent = st.checkbox("Enable facial emotion analysis during assessment", key="emotion_consent")
        return consent

    def initialize_camera(self):
        """Attempt to open the default camera."""
        if self.cap is None or not self.cap.isOpened():
            self.cap = cv2.VideoCapture(0)
            # Give camera a moment to warm up
            time.sleep(1)
        return self.cap.isOpened()

    def get_frame(self):
        """Capture and return a single frame."""
        if self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                return frame
        return None

    def release(self):
        """Release the camera resources."""
        if self.cap:
            self.cap.release()
            self.cap = None

    def show_status(self):
        """Display a visible indicator in Streamlit."""
        st.success("🟢 Camera Active (Emotion Sampling in Progress)")
