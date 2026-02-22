"""Input validation utilities."""


def validate_resume_json(data: dict) -> list[str]:
    """Validate that the resume JSON has required sections.

    Returns a list of validation errors (empty if valid).
    """
    errors = []

    # Must have basics
    if not data.get("basics"):
        errors.append("Missing 'basics' section (name, location required)")
    else:
        basics = data["basics"]
        if not basics.get("name"):
            errors.append("Missing candidate name in 'basics'")

    # Must have sections
    sections = data.get("sections")
    if not sections:
        errors.append("Missing 'sections' — need at least skills and education")
    else:
        # Skills check
        skills = sections.get("skills")
        if not skills or not skills.get("items"):
            errors.append("Missing or empty 'skills' section")

        # Education check (needed for CGPA)
        education = sections.get("education")
        if not education or not education.get("items"):
            errors.append("Missing or empty 'education' section")

    return errors
