# MindScale AI 🛡️

A modular Streamlit application for mental wellness.

## Structure

```
mindscale-ai/
├── app.py              # Main entry point
├── database/
│   └── db.py           # SQLite database
├── auth/
│   └── auth.py         # Authentication
├── pages/
│   ├── dashboard.py
│   ├── emotion_detection.py
│   ├── questionnaire.py
│   ├── nlp_analysis.py
│   ├── voice_analysis.py
│   └── chatbot.py
└── utils/
    └── scoring.py      # Score utilities
```

## Setup

```bash
cd mindscale-ai
pip install -r requirements.txt
streamlit run app.py
```

## Usage

1. Run the app and open in browser
2. Use **Demo Login** to try without an account, or register a new user
3. Navigate between pages using the sidebar
4. Dashboard shows a placeholder wellness score

## Features (Planned)

- Emotion detection
- Questionnaire assessments
- NLP text analysis
- Voice analysis
- AI Chatbot

