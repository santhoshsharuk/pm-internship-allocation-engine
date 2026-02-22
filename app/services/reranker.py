"""Gemini semantic re-ranking service."""

import json
from app.config.settings import is_gemini_available, TOP_K_RESULTS
from app.utils.logger import logger


def rerank_with_gemini(
    candidate_profile: dict,
    top_n_results: list[dict],
    top_k: int | None = None,
) -> list[dict]:
    """Re-rank Top-N results using Gemini semantic understanding.

    Takes the top 10 rule-based results and uses Gemini to
    semantically compare each with the candidate, returning top 5.
    """
    if top_k is None:
        top_k = TOP_K_RESULTS

    if not is_gemini_available():
        logger.info("Gemini not available — returning rule-based ranking")
        return top_n_results[:top_k]

    try:
        from app.services.gemini_service import _get_model

        model = _get_model()
        if not model:
            return top_n_results[:top_k]

        # Build batch prompt for efficiency (single API call)
        internship_summaries = []
        for i, intern in enumerate(top_n_results):
            internship_summaries.append(
                f"{i + 1}. {intern['internship_id']} - {intern['company_name']} | "
                f"Domain: {intern['domain']} | "
                f"Skills: {', '.join(intern['required_skills'])} | "
                f"Location: {intern['location']} ({intern['mode']}) | "
                f"Stipend: ₹{intern['stipend']}/mo | "
                f"Min CGPA: {intern['min_cgpa']}"
            )

        prompt = f"""You are an AI internship matching expert. Evaluate how well this candidate matches each internship.

CANDIDATE:
- Name: {candidate_profile['name']}
- Skills: {', '.join(candidate_profile['skills'])}
- Education: {candidate_profile['education']}
- CGPA: {candidate_profile['cgpa']}
- Location: {candidate_profile['location']}
- Domain Interest: {candidate_profile['domain_interest']}
- Experience: {candidate_profile['experience_summary']}

INTERNSHIPS:
{chr(10).join(internship_summaries)}

For each internship, provide:
1. A compatibility score from 0-100
2. A brief explanation (1-2 sentences) of why this is or isn't a good match

Return a JSON array sorted by score (highest first). Format:
[
  {{"index": 1, "score": 85, "explanation": "Strong match because..."}},
  ...
]

Consider: skill alignment, domain relevance, location compatibility, CGPA eligibility, career growth potential.
Return ONLY the JSON array, no markdown formatting."""

        response = model.generate_content(prompt)
        result_text = response.text.strip()

        # Clean markdown code blocks
        if result_text.startswith("```"):
            result_text = result_text.split("\n", 1)[-1]
            result_text = result_text.rsplit("```", 1)[0]

        rankings = json.loads(result_text)

        # Map AI scores and explanations back to results
        ai_map: dict[int, dict] = {}
        for item in rankings:
            idx = item.get("index", 0) - 1  # Convert 1-indexed to 0-indexed
            ai_map[idx] = {
                "ai_score": float(item.get("score", 0)),
                "ai_explanation": item.get("explanation", ""),
            }

        # Enrich results with AI data
        for i, result in enumerate(top_n_results):
            if i in ai_map:
                result["ai_score"] = ai_map[i]["ai_score"]
                result["ai_explanation"] = ai_map[i]["ai_explanation"]
            else:
                result["ai_score"] = None
                result["ai_explanation"] = ""

        # Re-sort by AI score (where available)
        reranked = sorted(
            top_n_results,
            key=lambda x: x.get("ai_score") or x["final_score"] * 100,
            reverse=True,
        )

        logger.info(f"Gemini re-ranked {len(top_n_results)} → returning top {top_k}")
        return reranked[:top_k]

    except Exception as e:
        logger.warning(f"Gemini re-ranking failed: {e}")
        # Fallback: return rule-based top-k
        return top_n_results[:top_k]
