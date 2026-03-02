"""
MindGuard AI - Pages Package
Contains all application page modules.
"""

from . import dashboard
from . import emotion_detection
from . import questionnaire
from . import nlp_analysis
from . import voice_analysis
from . import chatbot
from . import nearby_clinics

__all__ = [
    "dashboard",
    "emotion_detection",
    "questionnaire",
    "nlp_analysis",
    "voice_analysis",
    "chatbot",
    "nearby_clinics",
]
