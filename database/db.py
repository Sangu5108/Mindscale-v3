"""
MindGuard AI - Database Module
SQLite database initialization and connection management.
"""

import sqlite3
from pathlib import Path

# Database file path (relative to project root)
DB_PATH = Path(__file__).parent.parent / "mindguard.db"


def get_connection():
    """Get a SQLite database connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    return conn


def init_db():
    """Initialize database with required tables."""
    conn = get_connection()
    cursor = conn.cursor()

    # Migrate from old username schema to email if needed
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    if cursor.fetchone():
        cursor.execute("PRAGMA table_info(users)")
        columns = [row[1] for row in cursor.fetchall()]
        if "username" in columns and "email" not in columns:
            cursor.execute("DROP TABLE users")

    # Users table (email-based auth)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Scores table (for storing assessment results)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            score_type TEXT NOT NULL,
            score_value REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Questionnaire responses (stores full response data)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS questionnaire_responses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            questionnaire_id TEXT NOT NULL,
            responses TEXT NOT NULL,
            total_score INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


def get_user_by_email(email: str):
    """Fetch user by email. Returns None if not found."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE email = ?", (email.lower().strip(),))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def create_user(email: str, password_hash: str) -> tuple[bool, str]:
    """
    Create a new user. Returns (success, message).
    success: True if user was created, False otherwise.
    message: Success or error message for the user.
    """
    email = email.lower().strip()
    if not email or "@" not in email:
        return False, "Please enter a valid email address."
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (email, password_hash) VALUES (?, ?)",
            (email, password_hash)
        )
        conn.commit()
        conn.close()
        return True, "Account created successfully! Please login."
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."


def save_score(user_id: int, score_type: str, score_value: float):
    """Save a score for a user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO scores (user_id, score_type, score_value) VALUES (?, ?, ?)",
        (user_id, score_type, score_value)
    )
    conn.commit()
    conn.close()


def get_user_scores(user_id: int):
    """Retrieve all scores for a user."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM scores WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def save_questionnaire_response(user_id: int, questionnaire_id: str, responses: str, total_score: int):
    """Save questionnaire response (responses as JSON string)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO questionnaire_responses (user_id, questionnaire_id, responses, total_score) VALUES (?, ?, ?, ?)",
        (user_id, questionnaire_id, responses, total_score)
    )
    conn.commit()
    conn.close()


def get_questionnaire_responses(user_id: int, questionnaire_id: str | None = None):
    """Retrieve questionnaire responses for a user. Optionally filter by questionnaire_id."""
    conn = get_connection()
    cursor = conn.cursor()
    if questionnaire_id:
        cursor.execute(
            "SELECT * FROM questionnaire_responses WHERE user_id = ? AND questionnaire_id = ? ORDER BY created_at DESC",
            (user_id, questionnaire_id)
        )
    else:
        cursor.execute(
            "SELECT * FROM questionnaire_responses WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,)
        )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
