"""Pydantic response models for the API."""

from pydantic import BaseModel


class InternshipMatch(BaseModel):
    """A single internship match result."""

    internship_id: str
    company_name: str
    domain: str
    location: str
    mode: str
    duration_months: int
    stipend: int
    required_skills: list[str]
    capacity: int
    min_cgpa: float

    # Scoring
    final_score: float
    skill_match_pct: float
    location_match: float
    cgpa_score: float

    # AI
    ai_score: float | None = None
    ai_explanation: str = ""

    # Breakdown
    matched_skills: list[str] = []
    missing_skills: list[str] = []


class CandidateProfile(BaseModel):
    """Extracted candidate profile summary."""

    name: str
    location: str
    cgpa: float
    skills: list[str]
    domain_interest: str
    experience_summary: str
    education: str


class MatchResponse(BaseModel):
    """Full response from the matching endpoint."""

    success: bool = True
    candidate: CandidateProfile
    recommended_internships: list[InternshipMatch]
    total_internships_analyzed: int
    gemini_used: bool = False
    message: str = ""
