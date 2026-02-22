"""Rule-based matching and scoring engine."""

from app.config.constants import SKILL_WEIGHT, LOCATION_WEIGHT, CGPA_WEIGHT
from app.utils.skill_normalizer import normalize_skills
from app.utils.logger import logger


def calculate_match_scores(
    candidate_profile: dict,
    internships: list[dict],
    top_n: int = 10,
) -> list[dict]:
    """Calculate compatibility scores for all internships and return Top-N.

    Scoring formula:
        Final Score = 0.6 × Skill Match + 0.2 × Location Match + 0.2 × CGPA Score

    Returns list of internship dicts with added scoring fields, sorted desc.
    """
    candidate_skills = set(candidate_profile["skills"])
    candidate_location = candidate_profile["location"].lower().strip()
    candidate_cgpa = candidate_profile["cgpa"]

    scored_results = []

    for internship in internships:
        # ── Skill Match (Jaccard-like similarity) ──
        intern_skills = normalize_skills(internship["required_skills"])
        matched = candidate_skills & intern_skills
        total_unique = candidate_skills | intern_skills

        if len(total_unique) > 0:
            # Use a modified Jaccard that weights toward required skills
            required_covered = len(matched) / len(intern_skills) if intern_skills else 0
            skill_match = required_covered
        else:
            skill_match = 0.0

        # ── Location Match ──
        intern_location = internship["location"].lower().strip()
        intern_mode = internship["mode"].lower().strip()

        if intern_mode == "remote":
            location_match = 1.0  # Remote = always matches
        elif candidate_location and candidate_location == intern_location:
            location_match = 1.0  # Exact city match
        elif intern_mode == "hybrid":
            location_match = 0.5  # Hybrid gets partial credit
        else:
            location_match = 0.0

        # ── CGPA Eligibility ──
        min_cgpa = internship["min_cgpa"]
        if candidate_cgpa >= min_cgpa:
            cgpa_score = 1.0
        elif candidate_cgpa > 0:
            cgpa_score = candidate_cgpa / min_cgpa  # Scaled ratio
        else:
            cgpa_score = 0.0

        # ── Final Score ──
        final_score = (
            SKILL_WEIGHT * skill_match
            + LOCATION_WEIGHT * location_match
            + CGPA_WEIGHT * cgpa_score
        )

        # Build result
        missing = intern_skills - candidate_skills
        result = {
            **internship,
            "final_score": round(final_score, 4),
            "skill_match_pct": round(skill_match * 100, 1),
            "location_match": round(location_match, 2),
            "cgpa_score": round(cgpa_score, 2),
            "matched_skills": sorted(list(matched)),
            "missing_skills": sorted(list(missing)),
        }
        scored_results.append(result)

    # Sort by final score descending
    scored_results.sort(key=lambda x: x["final_score"], reverse=True)

    logger.info(
        f"Scored {len(scored_results)} internships. "
        f"Top score: {scored_results[0]['final_score'] if scored_results else 'N/A'}"
    )

    return scored_results[:top_n]
