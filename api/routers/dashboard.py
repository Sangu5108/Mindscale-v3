from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from database.db import get_latest_mci, get_mci_history
from utils.scoring import grade_from_score
from utils.goal_service import get_goal_metrics

router = APIRouter()

@router.get("/{user_id}/metrics")
def get_dashboard_metrics(user_id: int):
    # Fetch MCI
    latest_mci = get_latest_mci(user_id)
    history = get_mci_history(user_id)
    
    # Fetch Goals
    goal_metrics = get_goal_metrics(user_id)
    
    response = {
        "has_data": False,
        "mci": None,
        "grade": None,
        "history": [],
        "goals": goal_metrics,
        "sub_scores": {}
    }
    
    if latest_mci:
        mci_score = latest_mci['mindscale_composite_index']
        response.update({
            "has_data": True,
            "mci": mci_score,
            "grade": grade_from_score(mci_score),
            "history": history,
            "sub_scores": {
                "depression": latest_mci['phq9_score'],
                "anxiety": latest_mci['gad7_score'],
                "stress": latest_mci['pss_score'],
                "burnout": latest_mci['mbi_score']
            }
        })
        
    return response
