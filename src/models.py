from pydantic import BaseModel
from typing import List


class ResumeData(BaseModel):
    candidate_name: str
    email: str
    phone: str
    education: List[str]
    experience: List[str]
    technical_skills: List[str]
    soft_skills: List[str]
    frameworks: List[str]
    tools: List[str]
    certifications: List[str]


class CandidateEvaluation(BaseModel):
    score: int
    strengths: List[str]
    weaknesses: List[str]
    recommendation: str