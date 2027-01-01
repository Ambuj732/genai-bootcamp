import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory of Day-09
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

# Load environment variables from .env (if present), overriding stale shell values
load_dotenv(dotenv_path=ENV_PATH, override=True)

# Directory & output file paths
PROMPTS_DIR = BASE_DIR / "prompts"
OUTPUTS_DIR = BASE_DIR / "outputs"
JWT_COMPARISON_FILE = OUTPUTS_DIR / "jwt_comparison.txt"
REACT_QUESTIONS_FILE = OUTPUTS_DIR / "react_questions.json"
NODEJS_ROADMAP_FILE = OUTPUTS_DIR / "nodejs_roadmap.md"

# API & Model configuration
API_KEY = (os.getenv("GEMINI_API_KEY") or "").strip() or None
MODEL_NAME = (os.getenv("MODEL_NAME") or "gemini-flash-latest").strip()

# Generation defaults
DEFAULT_TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "2000"))

DEFAULT_ROLE = "You are a Senior Google Engineer."


def warn_if_missing_api_key() -> bool:
    """Prints a warning if GEMINI_API_KEY is missing or still a placeholder."""
    if not API_KEY or API_KEY == "YOUR_API_KEY":
        print(
            "[Warning] GEMINI_API_KEY is missing or using a placeholder. "
            "Set it in Day-09/.env or your environment to enable live AI responses."
        )
        return False
    return True
