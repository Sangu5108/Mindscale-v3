"""
MindGuard AI - Voice Analysis Page

Simple voice analysis using microphone input and librosa features.

Features:
- Record ~10 seconds of audio from microphone
- Extract basic features (pitch, energy, speech rate)
- Compute a simple stress score (0–100)
"""

import io
from typing import Dict, Optional, Tuple

import librosa
import numpy as np
import streamlit as st


def extract_voice_features(
    audio_bytes: bytes,
    sr: int = 16000,
) -> Optional[Dict[str, float]]:
    """
    Extract simple voice features from raw audio bytes using librosa.

    Returns a dict with:
    - pitch_mean_hz
    - energy_mean
    - speech_rate_est
    """
    try:
        # Load audio with librosa (mono)
        y, sr = librosa.load(io.BytesIO(audio_bytes), sr=sr, mono=True)
    except Exception:
        return None

    if y.size == 0:
        return None

    # Trim leading / trailing silence for more robust stats
    y_trimmed, _ = librosa.effects.trim(y, top_db=25)
    if y_trimmed.size == 0:
        y_trimmed = y

    # Energy (RMS)
    rms = librosa.feature.rms(y=y_trimmed)[0]
    energy_mean = float(np.mean(rms))

    # Pitch estimation using librosa.yin (fundamental frequency)
    f0 = librosa.yin(
        y_trimmed,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C7"),
    )
    # Filter out unvoiced / invalid values
    f0 = f0[np.isfinite(f0)]
    pitch_mean_hz = float(np.mean(f0)) if f0.size > 0 else 0.0

    # Speech-rate proxy using zero-crossing rate (more activity → higher rate)
    zcr = librosa.feature.zero_crossing_rate(y_trimmed)[0]
    zcr_mean = float(np.mean(zcr))

    # Very rough speech rate estimate (scaled zcr)
    speech_rate_est = float(zcr_mean * 100)

    return {
        "pitch_mean_hz": pitch_mean_hz,
        "energy_mean": energy_mean,
        "speech_rate_est": speech_rate_est,
    }


def compute_stress_score(features: Dict[str, float]) -> Tuple[int, str]:
    """
    Compute a simple stress score (0–100) from extracted features.

    Heuristic:
    - Higher energy and higher speech rate → higher stress
    - Pitch is included but with small weight (people vary a lot)
    """
    pitch = features.get("pitch_mean_hz", 0.0)
    energy = features.get("energy_mean", 0.0)
    speech_rate = features.get("speech_rate_est", 0.0)

    # Normalize features into rough 0–1 ranges
    # These ranges are heuristic and just for demo purposes.
    norm_energy = np.clip(energy / 0.1, 0.0, 1.0)  # 0–0.1 RMS
    norm_rate = np.clip(speech_rate / 50.0, 0.0, 1.0)  # 0–50 arbitrary units
    norm_pitch = np.clip((pitch - 80.0) / 200.0, 0.0, 1.0)  # 80–280 Hz

    # Weighted sum (energy + speech rate matter more than pitch)
    raw = 0.4 * norm_energy + 0.4 * norm_rate + 0.2 * norm_pitch
    score = int(round(np.clip(raw, 0.0, 1.0) * 100))

    if score < 35:
        level = "low"
    elif score < 70:
        level = "moderate"
    else:
        level = "high"

    return score, level


def render():
    """Render the voice analysis page."""
    st.markdown("# 🎤 Voice Analysis")
    st.markdown("Record a ~10 second voice sample and get a simple stress score based on your speech.")
    st.markdown("---")

    st.markdown("### Step 1: Record your voice (about 10 seconds)")
    st.caption("When you click the button below, speak continuously for around 10 seconds, then stop the recording.")

    # Import the recorder lazily so the rest of the app still works if it is missing.
    try:
        from audio_recorder_streamlit import audio_recorder  # type: ignore
    except ImportError:
        st.error(
            "The microphone recorder is not available. "
            "Please install it with:\n\n`pip install audio-recorder-streamlit`\n\n"
            "Then restart the app and return to this page."
        )
        return

    audio_bytes = audio_recorder(
        text="Click to record / stop",
        pause_threshold=2.0,
        sample_rate=16000,
    )

    if not audio_bytes:
        st.info("Click the button above, speak for about 10 seconds, then click again to stop.")
        return

    st.audio(audio_bytes, format="audio/wav")

    if st.button("Analyze voice"):
        with st.spinner("Extracting voice features..."):
            features = extract_voice_features(audio_bytes)

        if features is None:
            st.error("Could not read your audio. Please try recording again in a quiet environment.")
            return

        score, level = compute_stress_score(features)
        st.session_state.voice_score = score
        user_id = st.session_state.get("user_id")
        if user_id:
            from database.db import save_score  # local import
            save_score(user_id, "voice", float(score))

        st.markdown("---")
        st.subheader("Results")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Stress Score", f"{score} / 100")
        with col2:
            st.metric("Pitch (mean)", f"{features['pitch_mean_hz']:.1f} Hz")
        with col3:
            st.metric("Speech activity", f"{features['speech_rate_est']:.1f}")

        st.markdown("### Interpretation")
        if level == "low":
            st.success("Low stress level estimated from your voice.")
        elif level == "moderate":
            st.warning("Moderate stress level estimated from your voice.")
        else:
            st.error(
                "High stress level estimated from your voice. "
                "This is a rough indicator; consider taking a break or talking to someone if you feel overwhelmed."
            )

        st.caption(
            "Note: This is a very simple heuristic based only on acoustic features and is **not** a clinical assessment."
        )
