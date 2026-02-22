"""Gemini 2.5 Flash integration service."""

import json
from app.config.settings import GEMINI_API_KEY, GEMINI_MODEL, is_gemini_available
from app.utils.logger import logger

_model = None


def _get_model():
    """Lazy-initialize the Gemini model."""
    global _model
    if _model is None:
        try:
            import google.generativeai as genai

            genai.configure(api_key=GEMINI_API_KEY)
            _model = genai.GenerativeModel(GEMINI_MODEL)
            logger.info(f"Gemini model initialized: {GEMINI_MODEL}")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini: {e}")
            _model = None
    return _model


def enhance_resume(candidate_profile: dict) -> dict:
    """Use Gemini to enhance/normalize the candidate profile.

    Returns the enhanced profile dict, or the original on failure.
    """
    if not is_gemini_available():
        logger.info("Gemini not available — skipping resume enhancement")
        return candidate_profile

    model = _get_model()
    if not model:
        return candidate_profile

    prompt = f"""Analyze this candidate profile and return a JSON object with these fields:
- normalized_skills: list of standardized technical skill names (remove duplicates, fix typos)
- primary_domain: one of [Data Science, Artificial Intelligence, Web Development, Software Development, Cloud Computing, Cyber Security, Data Analytics, Digital Marketing, IoT, Computer Vision]
- seniority_level: one of [Fresher, Junior, Mid-Level]
- key_strengths: list of 3-5 key technical strengths

Candidate Profile:
Name: {candidate_profile['name']}
Skills: {', '.join(candidate_profile['skills'])}
Education: {candidate_profile['education']}
CGPA: {candidate_profile['cgpa']}
Experience: {candidate_profile['experience_summary']}

Return ONLY the JSON object, no markdown formatting."""

    try:
        response = model.generate_content(prompt)
        result_text = response.text.strip()

        # Clean markdown code blocks if present
        if result_text.startswith("```"):
            result_text = result_text.split("\n", 1)[-1]
            result_text = result_text.rsplit("```", 1)[0]

        enhanced = json.loads(result_text)

        # Merge enhancements into profile
        if "normalized_skills" in enhanced:
            candidate_profile["skills"] = sorted(
                list(set(candidate_profile["skills"]) | set(s.lower() for s in enhanced["normalized_skills"]))
            )
        if "primary_domain" in enhanced:
            candidate_profile["domain_interest"] = enhanced["primary_domain"]

        logger.info(f"Gemini enhanced profile: domain={enhanced.get('primary_domain')}")
        return candidate_profile

    except Exception as e:
        logger.warning(f"Gemini resume enhancement failed: {e}")
        return candidate_profile
