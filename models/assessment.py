from pydantic import BaseModel, Field
from typing import List


class JobAnalysisRequest(BaseModel):
    job_title: str = Field(..., min_length=2)
    company_name: str = Field(..., min_length=2)
    recruiter_email: str
    company_website: str
    salary: str
    job_description: str


class JobAnalysisResponse(BaseModel):
    trust_score: int
    confidence: int
    risk_level: str
    positive_signals: List[str]
    red_flags: List[str]
    reasoning: str
    recommendations: List[str]