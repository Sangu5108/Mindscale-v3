# MindScale AI File Structure Overview  

This document provides a brief explanation of each file and directory in the repository to help you understand the project's architecture.

## Core Root Files
- `app.py`: The main entry point for the Streamlit application. Run this to start the app.
- `README.md`: Project documentation, overview, and setup instructions.
- `requirements.txt`: Python package dependencies required to run the application.
- `packages.txt`: System-level dependencies (often used for deployment environments like Streamlit Community Cloud).
- `nltk.txt`: NLTK (Natural Language Toolkit) datasets or models required for text processing.
- `readme2.txt`: This file, explaining the purpose of each file in the project.

## Configuration & Environment (`.` hidden directories/files)
- `.gitignore`: Specifies intentionally untracked files that Git should ignore (like `__pycache__` or `.env` files).
- `.git/`: Internal Git repository metadata tracking history and versions.
- `.devcontainer/`: Configuration for VS Code DevContainers, providing a consistent Docker-based development environment.
- `.streamlit/`: Configuration specific to the Streamlit framework (often contains theme settings or secrets).

## Authentication (`auth/`)
- `auth.py`: Handles core user authentication, login state, and registration logic.
- `google_fit_auth.py`: Manages OAuth integration and authentication specifically for Google Fit API access.
- `__init__.py`: Marks the directory as a Python package.

## Database (`database/`)
- `db.py`: Database connection, session management, and common query logic (likely interface with SQLite).
- `__init__.py`: Marks the directory as a Python package.

## Emotion Engine (`emotion_engine/`)
- `camera_manager.py`: Manages webcam access, permissions, and video stream handling for emotion detection.
- `emotion_model.py`: Core machine learning model wrapper for processing images and detecting facial emotions.
- `emotion_sampler.py`: Logic for periodic sampling of video frames ensuring real-time emotion analysis without UI blocking.
- `emotion_scoring.py`: Calculates wellness scores based on the distribution and intensity of detected emotions.
- `__init__.py`: Marks the directory as a Python package.

## NLP Engine (`nlp_engine/`)
- `keystroke_analytics.py`: Analyzes user typing patterns (e.g., speed, hesitation, backspaces) as a biometric indicator of state of mind.
- `keystroke_tracker.py`: Tracks and aggregates raw keystroke data events from the frontend.
- `nlp_service.py`: Core application logic for text sentiment and semantic analysis processing.
- `questions.json`: Static configuration or dataset containing predefined NLP-related prompts or conversational sequences.
- `scoring.py`: Computes wellness scores derived from the NLP service's text analysis.
- `selection_service.py`: Helper logic handling specific text selections or conversational routing tasks.
- `component/index.html`: Custom HTML web component acting as a bridge for custom frontend interactions (like keystroke tracking).
- `component/__init__.py`: Marks the component subdivision as a Python package.
- `__init__.py`: Marks the directory as a Python package.

## Pages (`pages/`)
Streamlit multipage routing directory. Every `.py` file here appears in the app's sidebar.
- `chatbot.py`: Streamlit page hosting the interactive AI mental health support chatbot.
- `dashboard.py`: The central hub displaying the user's overall wellness scores, historical data, and metrics.
- `goal_tracker.py`: Interface for users to set, manage, and track progress on their mental wellness goals.
- `nearby_clinics.py`: Search and mapping interface helping users locate mental health professionals geographically.
- `nlp_analysis.py`: A dedicated workspace for users to submit lengthy journal entries for detailed sentiment analysis.
- `questionnaire.py`: Dynamic view rendering clinical assessments and managing user test-taking flows.
- `voice_analysis.py`: Interface dedicated to capturing and analyzing vocal tone/stress patterns.
- `__init__.py`: Marks the directory as a Python package.

## Questionnaire Engine (`questionnaire_engine/`)
- `logic.py`: Core business logic directing questionnaire flow, state transitions, and validation.
- `renderer.py`: Streamlit UI components for consistently rendering various question types (multiple choice, scale, text).
- `schema.json`: Strict JSON schema establishing the necessary format/structure for valid questionnaire templates.
- `scoring.py`: Implements clinical rubrics to score completed questionnaires accurately.
- `__init__.py`: Marks the directory as a Python package.

## Questionnaires (`questionnaires/`)
- `questionnaire_gad7.py`: Content and contextual logic for the GAD-7 (Generalized Anxiety Disorder) assessment.
- `questionnaire_loader.py`: Utility managing the loading, parsing, and caching of existing questionnaire definitions.
- `questionnaire_phq9.py`: Content and contextual logic for the PHQ-9 (Patient Health Questionnaire for depression).
- `__init__.py`: Marks the directory as a Python package.

## Utilities (`utils/`)
- `ai_service.py`: Facade/Integration layer for external AI APIs (e.g., OpenAI or Anthropic) used by the chatbot or summarization.
- `goal_service.py`: Helper logic and CRUD operations specifically managing user wellness goals.
- `google_fit_service.py`: Transforms and handles health data retrieved from the Google Fit API.
- `scoring.py`: Generalized scoring utility functions reusable across different assessment engines.
- `scoring_service.py`: Centralized aggregation layer combining sub-scores (NLP, emotion, assessments) into a unified wellness metric.
- `__init__.py`: Marks the directory as a Python package.
