from pydantic import BaseModel
from typing import Dict

class AnalysisResult(BaseModel):
    video_id: str
    frames_extracted: int
    violations: Dict[str, int]
    carelessness_score: int
    final_rating: int
    risk_level: str