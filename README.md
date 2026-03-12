# MindScale AI

MindScale AI is a modern mental wellness platform that combines clinical psychology with advanced speech and text analysis.

## Overview
MindScale AI was recently upgraded from a monolithic Streamlit application into a modern two-tier architecture:
- **Backend:** A robust **FastAPI** service encapsulating machine learning models, database interactions, and clinical scoring logic. 
- **Frontend:** A beautiful, responsive, and animated user interface built with **React**, **Vite**, **TypeScript**, and **Tailwind CSS v4**.

## Architecture & Tech Stack

### 1. The Backend (Python/FastAPI)
The core logic resides in a centralized API architecture.
- **Framework:** FastAPI (served via Uvicorn)
- **Database:** SQLite3 for managing users, scores, emotional analysis, and history.
- **Mental Health Engines:**
  - `questionnaire_engine/`: Calculates scores for PHQ-9, GAD-7, PSS, MBI, and computes the MindScale Composite Index (MCI).
  - `nlp_engine/`: Uses NLTK and TextBlob for semantic linguistic text analysis and keystroke cadence stress detection.
  - `emotion_engine/`: Calculates variations in emotional state from acoustic payloads.

### 2. The Frontend (React/Vite)
A modern client-side application found in the `frontend/` directory.
- **Framework:** React 19 + TypeScript
- **Bundler/Dev Server:** Vite
- **Styling:** Tailwind CSS v4 using a custom styling palette (`--color-brand-blue`, `--color-brand-purple`, `--color-brand-bg`).
- **Routing:** React Router v7 (`react-router-dom`) handling the step-by-step guided journey mode.
- **Data Fetching:** Axios for connecting to the REST API wrapper.
- **Charting:** Recharts for dynamic visual goal tracking.

---

## How to Run Locally

Because of the decoupled architecture, you must run the **backend server** and **frontend server** in two separate terminal windows.

### Step 1: Start the FastAPI Backend
Ensure you are in the project root directory where the Python virtual environment is activated.

```bash
# Navigate to project root
cd /path/to/mindscale_v3

# Add the root directory to your PYTHONPATH so imports work correctly
export PYTHONPATH=$(pwd):$PYTHONPATH

# Start the uvicorn server on port 8000
uvicorn api.main:app --reload --port 8000
```
*The backend API and interactive Swagger documentation will be available at `http://localhost:8000/docs`.*

### Step 2: Start the React Frontend
Open a new terminal session and navigate to the frontend folder.

```bash
# Navigate to the frontend directory
cd /path/to/mindscale_v3/frontend

# Install node modules (if you haven't already)
npm install

# Start the Vite development server
npm run dev
```
*The frontend application will be available at `http://localhost:3000` (or whichever port Vite allocates).*

---

## Project Structure
```
mindscale_v3/
│
├── api/                   # REST API logic
│   ├── main.py            # FastAPI Entrypoint
│   └── routers/           # Endpoint controllers (auth, dashboard, assessments, etc.)
│
├── frontend/              # The React Web Application
│   ├── src/
│   │   ├── pages/         # React Components (Login, Dashboard, Journal, Voice, etc.)
│   │   ├── context/       # React Context Providers (AuthContext.tsx)
│   │   ├── services/      # Axios API definition
│   │   ├── App.tsx        # Router Definitions
│   │   └── index.css      # Core Tailwind CSS configuration
│
├── database/              # SQLite DB logic and interactions
├── emotion_engine/        # Acoustic emotion ML processing
├── nlp_engine/            # NLP text evaluation algorithms
├── questionnaire_engine/  # Clinical scoring logic
│
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## Initial Setup & Demo Data
The application requires users to exist in the local SQLite database (`MindScale.db`).
- **Demo Mode:** When starting fresh, the simplest way to test the system is to click the "Use Demo Login" text button on the React login screen. If the backend is running, this authenticates a demo user (`demo@mindscale.ai`). Note: If the backend database is empty, you must first register this user via the `/api/auth/register` endpoint using the interactive docs at `http://localhost:8000/docs`.

---
*Created by the Google DeepMind Antigravity AI Assistant.*
