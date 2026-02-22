"""Internship CSV data loader service."""

import pandas as pd
from pathlib import Path
from app.config.settings import CSV_PATH
from app.utils.logger import logger

# In-memory cache
_internships_cache: list[dict] | None = None


def load_internships(force_reload: bool = False) -> list[dict]:
    """Load internship data from CSV, with in-memory caching."""
    global _internships_cache

    if _internships_cache is not None and not force_reload:
        return _internships_cache

    csv_path = Path(CSV_PATH)
    if not csv_path.exists():
        # Try relative to project root
        alt_path = Path(__file__).parent.parent.parent / "PM - Sheet1.csv"
        if alt_path.exists():
            csv_path = alt_path
        else:
            logger.error(f"CSV file not found at {CSV_PATH}")
            raise FileNotFoundError(f"Internship CSV not found: {CSV_PATH}")

    logger.info(f"Loading internships from {csv_path}")
    df = pd.read_csv(csv_path)

    internships = []
    for _, row in df.iterrows():
        # Parse semicolon-delimited skills
        raw_skills = str(row.get("required_skills", ""))
        skills = [s.strip() for s in raw_skills.split(";") if s.strip()]

        internship = {
            "internship_id": str(row["internship_id"]),
            "company_name": str(row["company_name"]),
            "domain": str(row["domain"]),
            "required_skills": skills,
            "location": str(row["location"]),
            "mode": str(row["mode"]),
            "duration_months": int(row["duration_months"]),
            "stipend": int(row["stipend"]),
            "capacity": int(row["capacity"]),
            "min_cgpa": float(row["min_cgpa"]),
        }
        internships.append(internship)

    _internships_cache = internships
    logger.info(f"Loaded {len(internships)} internships from CSV")
    return internships


def get_internship_count() -> int:
    """Return the count of loaded internships."""
    try:
        return len(load_internships())
    except FileNotFoundError:
        return 0
