from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

from questionnaire_engine.scoring import calculate_composite_index
from database.db import save_assessment_summary

router = APIRouter()

class QuestionnaireResponses(BaseModel):
    user_id: int
    phq9: List[int]
    gad7: List[int]
    pss: List[int]
    mbi: List[int]

@router.post("/submit")
def submit_assessment(data: QuestionnaireResponses):
    # Construct schema matching what scoring expects
    mock_schema = {
        "questionnaires": [
            {"id": "phq9", "type": "likert", "questions": [{"id": f"q{i}", "type": "likert"} for i in range(len(data.phq9))], "composite_weight": 0.3, "risk_bands": [{"min": 0, "max": 27, "label": "Mock"}]},
            {"id": "gad7", "type": "likert", "questions": [{"id": f"q{i}", "type": "likert"} for i in range(len(data.gad7))], "composite_weight": 0.3, "risk_bands": [{"min": 0, "max": 21, "label": "Mock"}]},
            {"id": "pss", "type": "likert", "questions": [{"id": f"q{i}", "type": "likert"} for i in range(len(data.pss))], "composite_weight": 0.2, "risk_bands": [{"min": 0, "max": 40, "label": "Mock"}]},
            {"id": "mbi", "type": "likert", "questions": [{"id": f"q{i}", "type": "likert"} for i in range(len(data.mbi))], "composite_weight": 0.2, "risk_bands": [{"min": 0, "max": 132, "label": "Mock"}]},
        ]
    }
    
    # Format answers
    all_responses = {
        "phq9": {f"q{i}": val for i, val in enumerate(data.phq9)},
        "gad7": {f"q{i}": val for i, val in enumerate(data.gad7)},
        "pss": {f"q{i}": val for i, val in enumerate(data.pss)},
        "mbi": {f"q{i}": val for i, val in enumerate(data.mbi)}
    }
    
    results = calculate_composite_index(mock_schema, all_responses)
    
    # Save the composite summary
    save_assessment_summary(
        data.user_id, 
        results['composite_score'], 
        results['overall_risk'], 
        results['individual_scores']
    )
    
    return results

