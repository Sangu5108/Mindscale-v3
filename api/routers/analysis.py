import time
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from nlp_engine.nlp_service import analyze_text
from nlp_engine.keystroke_analytics import process_keystrokes
from database.db import save_emotion_log

router = APIRouter()

class JournalRequest(BaseModel):
    user_id: int
    text: str
    typing_speed: float
    backspace_count: int

@router.post("/journal")
def analyze_journal(req: JournalRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Journal entry cannot be empty")
        
    nlp_results = analyze_text(req.text)
    
    # Mocking keystroke events based on the simple floats provided by the UI dummy
    mock_events = [
        {'type': 'keydown', 'key': 'a', 'ts': 0},
        {'type': 'keydown', 'key': 'Backspace', 'ts': 500}
    ] * req.backspace_count
    
    # Ensure duration matches the mock typing speed
    duration_ms = req.typing_speed * 1000
    if mock_events:
        mock_events.append({'type': 'keydown', 'key': 'Enter', 'ts': duration_ms})
        
    keystroke_results = process_keystrokes(mock_events)
    
    keystroke_score = keystroke_results['avg_speed'] * 0.5 + keystroke_results['correction_ratio'] * 50
    linguistic_score = nlp_results['sentiment_score'] * 100
    nlp_composite = (linguistic_score * 0.6) + (keystroke_score * 0.4)
    
    save_emotion_log(req.user_id, {"nlp_composite": nlp_composite, "tone": nlp_results['sentiment_label']}, "journal")
    
    return {
        "linguistic_score": linguistic_score,
        "keystroke_score": keystroke_score,
        "composite_score": nlp_composite,
        "tone": nlp_results['sentiment_label']
    }

@router.post("/voice")
async def analyze_voice(user_id: int = Form(...), audio: UploadFile = File(...)):
    # Simulate processing time as done in streamlit prototype
    time.sleep(2)
    
    # Placeholder ML Inference payload
    voice_stress = 42.5
    sentiment_score = 65.0
    
    save_emotion_log(user_id, {"voice_stress": voice_stress, "sentiment_score": sentiment_score}, "voice_acoustic")
    
    return {
        "voice_stress": voice_stress,
        "sentiment_score": sentiment_score,
        "overall_impact": (voice_stress + (100-sentiment_score)) / 2,
        "message": "Voice analysis complete."
    }
