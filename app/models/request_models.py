"""Pydantic request models for the API."""

from pydantic import BaseModel
from typing import Any, Optional


class ResumeInput(BaseModel):
    """Accepts the full resume JSON structure.

    The model is flexible — it accepts the complete resume JSON from
    Reactive Resume format and extracts what it needs internally.
    """

    # Core fields we parse
    basics: Optional[dict[str, Any]] = None
    summary: Optional[dict[str, Any]] = None
    sections: Optional[dict[str, Any]] = None
    picture: Optional[dict[str, Any]] = None
    customSections: Optional[list[dict[str, Any]]] = None
    metadata: Optional[dict[str, Any]] = None

    class Config:
        extra = "allow"  # Accept any additional fields
