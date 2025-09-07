from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import shutil
import os

from main import RecruitmentSystem
from models import Candidate

# Initialize FastAPI + Recruitment system
app = FastAPI(title="Recruitment System API", version="1.0")
system = RecruitmentSystem()

# Allow Angular frontend (adjust domain when deploying)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # replace with ["http://localhost:4200", "https://your-frontend.com"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploaded_resumes"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ------------------------------
# MODELS
# ------------------------------

class CandidateOut(BaseModel):
    id: str
    name: str
    email: str
    status: str
    round1_score: float
    round2_score: float
    round3_score: float
    technical_skills: List[str] = []
    achievements: List[str] = []

class Question(BaseModel):
    id: int
    skill: str
    question: str
    options: List[str]
    correct_answer: str
    difficulty: str

class AnswersIn(BaseModel):
    answers: Dict[int, str]  # {questionId: "A"}


# ------------------------------
# ENDPOINTS
# ------------------------------

@app.post("/candidates")
async def register_candidate(
    name: str = Form(...),
    email: str = Form(...),
    resume: UploadFile = Form(...)
):
    """Register a candidate with resume upload"""
    file_path = os.path.join(UPLOAD_DIR, resume.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(resume.file, f)

    candidate_id = system.register_candidate(name, email, file_path)
    return {"candidateId": candidate_id}


@app.get("/candidates", response_model=List[CandidateOut])
async def list_candidates():
    """List all candidates"""
    return [
        CandidateOut(
            id=cid,
            name=c.name,
            email=c.email,
            status=c.status,
            round1_score=c.round1_score,
            round2_score=c.round2_score,
            round3_score=c.round3_score,
            technical_skills=c.technical_skills or [],
            achievements=c.achievements or []
        )
        for cid, c in system.candidates.items()
    ]


@app.get("/candidates/{candidate_id}", response_model=CandidateOut)
async def get_candidate(candidate_id: str):
    """Get details of a single candidate"""
    c = system.candidates.get(candidate_id)
    if not c:
        raise HTTPException(404, "Candidate not found")
    return CandidateOut(
        id=candidate_id,
        name=c.name,
        email=c.email,
        status=c.status,
        round1_score=c.round1_score,
        round2_score=c.round2_score,
        round3_score=c.round3_score,
        technical_skills=c.technical_skills or [],
        achievements=c.achievements or []
    )


@app.post("/candidates/{candidate_id}/run")
async def run_full_process(candidate_id: str):
    """Run all recruitment rounds sequentially (blocking)"""
    if candidate_id not in system.candidates:
        raise HTTPException(404, "Candidate not found")

    system.run_recruitment_process(candidate_id)
    return {"started": True}


# ------------------------------
# ROUND 2: TECHNICAL TEST (Questions + Answers)
# ------------------------------

@app.get("/candidates/{candidate_id}/questions", response_model=List[Question])
async def get_questions(candidate_id: str):
    """Fetch generated questions for Round 2"""
    candidate = system.candidates.get(candidate_id)
    if not candidate:
        raise HTTPException(404, "Candidate not found")

    # If questions not generated yet, run only round 2 question generation
    if not getattr(candidate, "round2_questions", None):
        from tasks import RecruitmentTasks
        from agents import RecruitmentAgents
        from crewai import Crew, Process

        crew = Crew(
            agents=[RecruitmentAgents.technical_assessment_specialist()],
            tasks=[RecruitmentTasks.technical_assessment_task(candidate)],
            process=Process.sequential,
            verbose=False
        )
        result = crew.kickoff()
        # Store structured questions (for simplicity, treat result as raw string)
        candidate.round2_questions = candidate.technical_skills or []

    return candidate.round2_questions


@app.post("/candidates/{candidate_id}/answers")
async def submit_answers(candidate_id: str, body: AnswersIn):
    """Submit candidate answers for Round 2"""
    candidate = system.candidates.get(candidate_id)
    if not candidate:
        raise HTTPException(404, "Candidate not found")

    candidate.round2_answers = body.answers

    # Simple scoring: count matches (requires questions with correct_answer)
    score = 0
    total = 0
    if hasattr(candidate, "round2_questions") and candidate.round2_questions:
        for q in candidate.round2_questions:
            total += 1
            qid = q["id"]
            if body.answers.get(qid) == q["correct_answer"]:
                score += 1

    candidate.round2_score = (score / max(total, 1)) * 100
    candidate.status = "round2_pass" if candidate.round2_score >= 70 else "round2_fail"
    return {"score": candidate.round2_score, "status": candidate.status}


# ------------------------------
# ROUND 3: HR Interview (simulate for now)
# ------------------------------

@app.post("/candidates/{candidate_id}/hr")
async def run_hr_interview(candidate_id: str):
    """Conduct HR interview (simulated)"""
    candidate = system.candidates.get(candidate_id)
    if not candidate:
        raise HTTPException(404, "Candidate not found")

    candidate.round3_score = system.conduct_hr_interview(candidate)
    if candidate.round3_score >= 70:
        candidate.status = "hired"
        system.send_success_email(candidate)
    else:
        candidate.status = "round3_fail"
        system.send_rejection_email(candidate, "Round 3 - HR Interview")

    return {"score": candidate.round3_score, "status": candidate.status}
