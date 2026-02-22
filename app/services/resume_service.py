"""Resume processing service — extracts candidate profile from resume JSON."""

import re
from app.utils.skill_normalizer import normalize_skills, extract_skills_from_keywords
from app.utils.logger import logger
from app.config.constants import DOMAIN_KEYWORDS


def extract_candidate_profile(resume_data: dict) -> dict:
    """Extract a structured candidate profile from resume JSON.

    Returns dict with: name, location, cgpa, skills, domain_interest,
    experience_summary, education
    """
    # ── Name & Location ──
    basics = resume_data.get("basics", {})
    name = basics.get("name", "Unknown Candidate")
    location = basics.get("location", "")

    # ── Education & CGPA ──
    sections = resume_data.get("sections", {})
    education_items = sections.get("education", {}).get("items", [])
    cgpa = 0.0
    education_str = ""
    college_cgpa = None  # Prioritize college CGPA

    # College-level degree keywords
    college_degrees = ["b.tech", "b.e", "btech", "be", "m.tech", "mtech",
                       "b.sc", "bsc", "m.sc", "msc", "bca", "mca",
                       "b.com", "bba", "mba", "bachelor", "master"]

    for edu in education_items:
        if edu.get("hidden"):
            continue
        grade_str = str(edu.get("grade", "0"))
        grade_val = _parse_grade(grade_str)
        degree = edu.get("degree", "")
        area = edu.get("area", "")
        school = edu.get("school", "")

        # Check if this is a college-level degree
        is_college = any(d in degree.lower() for d in college_degrees)

        if is_college:
            college_cgpa = grade_val
            education_str = f"{degree} in {area} from {school}".strip()
        elif grade_val > cgpa and college_cgpa is None:
            cgpa = grade_val
            if degree:
                education_str = f"{degree} in {area} from {school}".strip()

    # Use college CGPA if available, otherwise fall back to best grade
    if college_cgpa is not None:
        cgpa = college_cgpa

    # ── Skills ──
    skill_items = sections.get("skills", {}).get("items", [])
    raw_keywords = extract_skills_from_keywords(skill_items)
    normalized_skills = normalize_skills(raw_keywords)

    # Also extract skills from project descriptions
    project_items = sections.get("projects", {}).get("items", [])
    project_skills = _extract_skills_from_projects(project_items)
    normalized_skills.update(normalize_skills(project_skills))

    # ── Domain Interest ──
    domain_interest = _infer_domain(normalized_skills, education_items)

    # ── Experience Summary ──
    experience_items = sections.get("experience", {}).get("items", [])
    experience_summary = _build_experience_summary(experience_items)

    profile = {
        "name": name,
        "location": location,
        "cgpa": cgpa,
        "skills": sorted(list(normalized_skills)),
        "domain_interest": domain_interest,
        "experience_summary": experience_summary,
        "education": education_str,
    }

    logger.info(
        f"Extracted profile: {name}, {location}, CGPA={cgpa}, "
        f"{len(normalized_skills)} skills, domain={domain_interest}"
    )
    return profile


def _parse_grade(grade_str: str) -> float:
    """Parse CGPA/grade value from a string."""
    try:
        # Remove any non-numeric chars except decimal point
        cleaned = re.sub(r"[^\d.]", "", grade_str)
        if cleaned:
            val = float(cleaned)
            # Normalize if on 10-point scale
            if val > 10:
                val = val / 10
            return val
    except (ValueError, TypeError):
        pass
    return 0.0


def _infer_domain(skills: set[str], education_items: list[dict]) -> str:
    """Infer the candidate's primary domain from skills and education."""
    # Check education area
    for edu in education_items:
        area = edu.get("area", "").lower()
        for domain, keywords in DOMAIN_KEYWORDS.items():
            for kw in keywords:
                if kw in area:
                    return domain

    # Fallback: count skill matches per domain
    domain_scores: dict[str, int] = {}
    for domain, keywords in DOMAIN_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in skills)
        if score > 0:
            domain_scores[domain] = score

    if domain_scores:
        return max(domain_scores, key=domain_scores.get)

    return "General"


def _extract_skills_from_projects(projects: list[dict]) -> list[str]:
    """Extract technology/skill keywords from project descriptions."""
    skills = []
    tech_keywords = [
        "python", "javascript", "react", "django", "flask", "tensorflow",
        "pytorch", "firebase", "html", "css", "nodejs", "java", "c++",
        "aws", "docker", "machine learning", "deep learning", "nlp",
        "opencv", "arduino", "sql", "mongodb", "langchain", "llm",
    ]
    for proj in projects:
        if proj.get("hidden"):
            continue
        desc = proj.get("description", "").lower()
        name = proj.get("name", "").lower()
        combined = f"{name} {desc}"
        for kw in tech_keywords:
            if kw in combined:
                skills.append(kw)
    return skills


def _build_experience_summary(experience_items: list[dict]) -> str:
    """Build a brief experience summary string."""
    if not experience_items:
        return "No prior experience listed"

    summaries = []
    for exp in experience_items:
        if exp.get("hidden"):
            continue
        position = exp.get("position", "")
        company = exp.get("company", "")
        period = exp.get("period", "")
        if position and company:
            summaries.append(f"{position} at {company} ({period})")

    return "; ".join(summaries) if summaries else "No prior experience listed"
