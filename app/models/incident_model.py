from pydantic import BaseModel
from typing import List


class IncidentAnalysis(BaseModel):
    risk_level: str
    detected_problems: List[str]
    recommended_action: str
    explanation: str