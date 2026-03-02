"""
MindGuard AI - Emotion Detection Page
Facial emotion detection using webcam, OpenCV, and DeepFace.
"""

import os
import tempfile
import streamlit as st
import cv2
import numpy as np

# Emotion to wellness score mapping (0-100)
EMOTION_SCORE_MAP = {
    "happy": 90,
    "neutral": 70,
    "surprise": 60,
    "sad": 40,
    "disgust": 35,
    "angry": 30,
    "fear": 20,
}


def emotion_to_score(emotion: str) -> int:
    """
    Convert detected emotion to a wellness score (0-100).
    Returns the score for the given emotion, or 50 for unknown emotions.
    """
    return EMOTION_SCORE_MAP.get(emotion.lower(), 50)


def _analyze_with_deepface(image_input: str, detector_backend: str) -> dict | None:
    """
    Analyze emotion using DeepFace from an image file path.
    Returns a dict with keys: dominant_emotion, emotion_scores, score (0-100), or None.
    """
    try:
        from deepface import DeepFace
    except ImportError:
        raise ImportError(
            "DeepFace is required for emotion detection. Install with: pip install deepface"
        ) from None
    try:
        # DeepFace APIs sometimes accept positional path, sometimes keyword `img_path`.
        try:
            result = DeepFace.analyze(
                img_path=image_input,
                actions=["emotion"],
                enforce_detection=False,
                detector_backend=detector_backend,
            )
        except TypeError:
            result = DeepFace.analyze(
                image_input,
                actions=["emotion"],
                enforce_detection=False,
                detector_backend=detector_backend,
            )

        # DeepFace returns list when multiple faces, single dict for one face
        analysis = result[0] if isinstance(result, list) else result
        emotion = analysis["dominant_emotion"]
        scores = analysis["emotion"]
        score = emotion_to_score(emotion)
        return {
            "dominant_emotion": emotion,
            "emotion_scores": scores,
            "score": score,
        }
    except (ValueError, KeyError):
        # No face detected or analysis failed
        return None


def process_captured_image(image_bytes: bytes) -> np.ndarray | None:
    """Convert image bytes to OpenCV format (numpy BGR array)."""
    nparr = np.frombuffer(image_bytes, np.uint8)
    return cv2.imdecode(nparr, cv2.IMREAD_COLOR)


def _detect_face_bbox_opencv(image_bgr: np.ndarray) -> tuple[int, int, int, int] | None:
    """
    Detect a face bounding box using OpenCV Haar cascade.
    Returns (x, y, w, h) for the largest detected face, or None.
    """
    try:
        cascade_path = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
        face_cascade = cv2.CascadeClassifier(cascade_path)
    except Exception:
        return None

    if face_cascade.empty():
        return None

    gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
    # More permissive parameters for webcam images (lower resolution / lighting)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.05,
        minNeighbors=3,
        minSize=(40, 40),
    )
    if faces is None or len(faces) == 0:
        return None

    # Choose largest face
    x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
    return int(x), int(y), int(w), int(h)


def _crop_face(image_bgr: np.ndarray, bbox: tuple[int, int, int, int], pad_ratio: float = 0.25) -> np.ndarray:
    """Crop a face with padding ratio applied."""
    x, y, w, h = bbox
    pad = int(max(w, h) * pad_ratio)
    x1 = max(0, x - pad)
    y1 = max(0, y - pad)
    x2 = min(image_bgr.shape[1], x + w + pad)
    y2 = min(image_bgr.shape[0], y + h + pad)
    return image_bgr[y1:y2, x1:x2]


def _write_temp_jpg(image_bgr: np.ndarray) -> str:
    """Write a BGR image to a temporary jpg file and return the path."""
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        tmp_path = tmp.name
    cv2.imwrite(tmp_path, image_bgr)
    return tmp_path


def analyze_image_from_bytes(
    image_bytes: bytes,
    detector_backend: str = "opencv",
    use_opencv_crop: bool = True,
    crop_pad_ratio: float = 0.25,
) -> dict | None:
    """
    Run emotion detection on image bytes. Uses temp file for DeepFace compatibility.
    Returns emotion result dict or None if no face detected.
    """
    image = process_captured_image(image_bytes)
    if image is None:
        return None

    # Optional: detect + crop face first to improve reliability
    debug = {"used_crop": False, "bbox": None}
    face_img = image
    if use_opencv_crop:
        bbox = _detect_face_bbox_opencv(image)
        if bbox is not None:
            debug["used_crop"] = True
            debug["bbox"] = bbox
            face_img = _crop_face(image, bbox, pad_ratio=crop_pad_ratio)

    full_path = None
    face_path = None
    try:
        # Analyze cropped face first (if we cropped)
        if debug["used_crop"]:
            face_path = _write_temp_jpg(face_img)
            result = _analyze_with_deepface(face_path, detector_backend=detector_backend)
            if result:
                result["debug"] = debug
                return result

        # Fallback: analyze the full image
        full_path = _write_temp_jpg(image)
        result = _analyze_with_deepface(full_path, detector_backend=detector_backend)
        if result:
            result["debug"] = debug
        return result
    finally:
        for p in (full_path, face_path):
            if p and os.path.exists(p):
                os.unlink(p)


def get_emotion_score(image_bytes: bytes) -> int | None:
    """
    Run emotion detection and return the wellness score.
    Returns score (0-100) or None if no face detected.
    """
    result = analyze_image_from_bytes(image_bytes)
    return result["score"] if result else None


def render():
    """Render the emotion detection page."""
    st.markdown("# 😊 Emotion Detection")
    st.markdown("Capture your face from the webcam to detect emotions and get a wellness score.")
    st.markdown("---")

    with st.expander("Settings", expanded=False):
        detector_backend = st.selectbox(
            "DeepFace face detector backend",
            options=["opencv", "retinaface", "mtcnn"],
            index=0,
            help="If face detection fails, try 'retinaface' (more accurate but heavier).",
        )
        use_opencv_crop = st.checkbox(
            "Pre-crop face using OpenCV (recommended)",
            value=True,
            help="Detects a face first and crops it before emotion analysis.",
        )
        crop_pad_ratio = st.slider(
            "Crop padding",
            min_value=0.0,
            max_value=0.6,
            value=0.25,
            step=0.05,
            help="Adds padding around the detected face before analysis.",
        )
        show_debug = st.checkbox("Show debug preview", value=False)

    # Webcam capture
    st.subheader("Capture from Webcam")
    camera_image = st.camera_input("Take a photo for emotion analysis")

    if camera_image is not None:
        image_bytes = camera_image.getvalue()
        raw_image = process_captured_image(image_bytes)
        if raw_image is None:
            st.error("Could not read the image. Please try again.")
            return

        if show_debug:
            st.markdown("#### Captured image (debug)")
            st.image(cv2.cvtColor(raw_image, cv2.COLOR_BGR2RGB), use_container_width=True)

        # Run emotion detection
        try:
            with st.spinner("Analyzing emotion..."):
                result = analyze_image_from_bytes(
                    image_bytes,
                    detector_backend=detector_backend,
                    use_opencv_crop=use_opencv_crop,
                    crop_pad_ratio=crop_pad_ratio,
                )
        except ImportError:
            st.error(
                "**DeepFace is not installed.** Emotion detection requires DeepFace and its dependencies (including TensorFlow). "
                "Install with:\n\n`pip install deepface`\n\nNote: This may take a few minutes as TensorFlow is large."
            )
            return
        except ValueError as e:
            st.error(f"Emotion analysis failed: {e}")
            st.info("Try switching detector backend to `opencv` or `retinaface`, and ensure `tf-keras` is installed.")
            return

        if result is None:
            st.warning("No face detected. Try better lighting, face the camera, and remove occlusions (mask/hand).")
            st.info("Tip: Open Settings and switch detector backend to `retinaface` for better face detection.")
            return

        if show_debug and isinstance(result.get("debug"), dict):
            dbg = result["debug"]
            if dbg.get("bbox") is not None:
                x, y, w, h = dbg["bbox"]
                preview = raw_image.copy()
                cv2.rectangle(preview, (x, y), (x + w, y + h), (0, 255, 0), 2)
                st.markdown("#### Face detection (debug)")
                st.image(cv2.cvtColor(preview, cv2.COLOR_BGR2RGB), use_container_width=True)

        # Display results
        st.markdown("---")
        st.subheader("Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Detected Emotion", result["dominant_emotion"].capitalize())

        with col2:
            st.metric("Wellness Score", f"{result['score']}/100", "emotion-based")

        with col3:
            st.metric("Status", "✓ Analyzed")

        # Emotion breakdown (bar chart of emotion probabilities)
        st.markdown("#### Emotion Breakdown")
        emotion_scores = result["emotion_scores"]
        st.bar_chart(
            {em: [val] for em, val in emotion_scores.items()},
            height=300,
        )

        # Store score in session and database for history / dashboard
        st.session_state.last_emotion_score = result["score"]
        st.session_state.last_emotion = result["dominant_emotion"]
        st.session_state.emotion_score = result["score"]
        user_id = st.session_state.get("user_id")
        if user_id:
            from database.db import save_score  # local import to avoid circulars
            save_score(user_id, "emotion", float(result["score"]))

    else:
        st.info("👆 Use the camera above to capture your face. Ensure good lighting and face the camera directly.")
