"""Match internships endpoint — the core API."""

from fastapi import APIRouter, HTTPException
from app.models.request_models import ResumeInput
from app.models.response_models import MatchResponse, InternshipMatch, CandidateProfile
from app.services.resume_service import extract_candidate_profile
from app.services.internship_service import load_internships
from app.services.matching_engine import calculate_match_scores
from app.services.gemini_service import enhance_resume
from app.services.reranker import rerank_with_gemini
from app.utils.validators import validate_resume_json
from app.utils.logger import logger
from app.config.settings import TOP_N_FILTER, TOP_K_RESULTS, is_gemini_available

router = APIRouter()


@router.post("/api/match-internships", response_model=MatchResponse)
async def match_internships(resume: ResumeInput):
    """Match a candidate resume against available internships.

    Pipeline:
    1. Validate resume JSON
    2. Extract candidate profile
    3. (Optional) Enhance with Gemini
    4. Load internship data
    5. Rule-based scoring → Top N
    6. (Optional) Gemini re-ranking → Top K
    7. Return results
    """
    resume_data = resume.model_dump()

    # ── Step 1: Validate ──
    errors = validate_resume_json(resume_data)
    if errors:
        raise HTTPException(status_code=422, detail={"validation_errors": errors})

    # ── Step 2: Extract Profile ──
    logger.info("Extracting candidate profile...")
    profile = extract_candidate_profile(resume_data)

    # ── Step 3: Gemini Enhancement (optional) ──
    gemini_used = False
    if is_gemini_available():
        logger.info("Enhancing resume with Gemini...")
        profile = enhance_resume(profile)
        gemini_used = True

    # ── Step 4: Load Internships ──
    internships = load_internships()
    total_count = len(internships)
    logger.info(f"Loaded {total_count} internships for matching")

    # ── Step 5: Rule-Based Scoring ──
    logger.info("Running rule-based scoring engine...")
    top_n = calculate_match_scores(profile, internships, top_n=TOP_N_FILTER)

    # ── Step 6: Gemini Re-Ranking (optional) ──
    if gemini_used:
        logger.info("Re-ranking with Gemini semantic understanding...")
        final_results = rerank_with_gemini(profile, top_n, top_k=TOP_K_RESULTS)
    else:
        final_results = top_n[:TOP_K_RESULTS]

    # ── Step 7: Build Response ──
    candidate = CandidateProfile(
        name=profile["name"],
        location=profile["location"],
        cgpa=profile["cgpa"],
        skills=profile["skills"],
        domain_interest=profile["domain_interest"],
        experience_summary=profile["experience_summary"],
        education=profile["education"],
    )

    matches = [
        InternshipMatch(
            internship_id=r["internship_id"],
            company_name=r["company_name"],
            domain=r["domain"],
            location=r["location"],
            mode=r["mode"],
            duration_months=r["duration_months"],
            stipend=r["stipend"],
            required_skills=r["required_skills"],
            capacity=r["capacity"],
            min_cgpa=r["min_cgpa"],
            final_score=r["final_score"],
            skill_match_pct=r["skill_match_pct"],
            location_match=r["location_match"],
            cgpa_score=r["cgpa_score"],
            ai_score=r.get("ai_score"),
            ai_explanation=r.get("ai_explanation", ""),
            matched_skills=r.get("matched_skills", []),
            missing_skills=r.get("missing_skills", []),
        )
        for r in final_results
    ]

    msg = "AI-powered matching complete" if gemini_used else "Rule-based matching complete (add Gemini API key for AI re-ranking)"

    logger.info(f"Returning {len(matches)} matches for {profile['name']}")

    return MatchResponse(
        success=True,
        candidate=candidate,
        recommended_internships=matches,
        total_internships_analyzed=total_count,
        gemini_used=gemini_used,
        message=msg,
    )
