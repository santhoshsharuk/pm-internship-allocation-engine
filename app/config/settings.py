"""Application settings loaded from environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()

# Gemini AI
GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL: str = "gemini-2.5-flash-preview-05-20"

# Data
CSV_PATH: str = os.getenv("CSV_PATH", "app/data/internships.csv")

# Matching
TOP_N_FILTER: int = int(os.getenv("TOP_N_FILTER", "10"))
TOP_K_RESULTS: int = int(os.getenv("TOP_K_RESULTS", "5"))

# Server
HOST: str = os.getenv("HOST", "0.0.0.0")
PORT: int = int(os.getenv("PORT", "8000"))


def is_gemini_available() -> bool:
    """Check if Gemini API key is configured."""
    return bool(GEMINI_API_KEY) and GEMINI_API_KEY != "your_gemini_api_key_here"
