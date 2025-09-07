from typing import Dict, List, Any
from dataclasses import dataclass

from pydantic import BaseModel

@dataclass
class Candidate:
    name: str
    email: str
    resume_path: str
    resume_content: str = ""
    technical_skills: List[str] = None
    achievements: List[str] = None
    round1_score: float = 0.0
    round2_score: float = 0.0
    round3_score: float = 0.0
    status: str = "registered"  # registered, round1_pass, round1_fail, etc.

class ResumeAnalysis(BaseModel):
    overall_score: float
    technical_skills: List[str]
    achievements: List[str]
    feedback: str

class TechnicalAssessment(BaseModel):
    questions: List[Dict[str, Any]]
    score: float
    feedback: str