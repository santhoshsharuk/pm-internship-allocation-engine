"""Skill normalization utility."""

import re
from app.config.constants import SKILL_SYNONYMS


def normalize_skill(skill: str) -> str:
    """Normalize a single skill string to canonical form."""
    # Lowercase and strip
    s = skill.lower().strip()

    # Remove special chars except +, #, . (important for C++, C#, Node.js)
    s = re.sub(r"[^\w\s+#.]", "", s)

    # Strip leading label prefixes like "Programming: Python"
    if ":" in s:
        s = s.split(":", 1)[-1].strip()

    # Check synonym map
    if s in SKILL_SYNONYMS:
        s = SKILL_SYNONYMS[s]

    return s


def normalize_skills(skills: list[str]) -> set[str]:
    """Normalize a list of skills, returning unique canonical forms."""
    normalized = set()
    for skill in skills:
        n = normalize_skill(skill)
        if n and len(n) > 1:  # Skip empty or single-char artifacts
            normalized.add(n)
    return normalized


def extract_skills_from_keywords(items: list[dict]) -> list[str]:
    """Extract all skill keywords from resume skill items."""
    all_keywords = []
    for item in items:
        keywords = item.get("keywords", [])
        all_keywords.extend(keywords)

        # Also grab the category name if it contains useful info
        name = item.get("name", "")
        if name and "skill" not in name.lower():
            all_keywords.append(name)

    return all_keywords
