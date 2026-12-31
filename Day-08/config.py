import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory of Day-08
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

# Load environment variables from .env (if present), overriding stale shell values
load_dotenv(dotenv_path=ENV_PATH, override=True)

# File paths
CONVERSATION_FILE = BASE_DIR / "conversation.txt"
JSON_EXPORT_FILE = BASE_DIR / "conversation.json"

# API & Model configuration
API_KEY = (os.getenv("GEMINI_API_KEY") or "").strip() or None
MODEL_NAME = (os.getenv("MODEL_NAME") or "gemini-flash-latest").strip()

# Chat session & generation settings
MAX_HISTORY_MESSAGES = int(os.getenv("MAX_HISTORY_MESSAGES", "10"))
DEFAULT_TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "1500"))

SYSTEM_INSTRUCTION = (
    "You are an expert, friendly AI Coding Mentor. "
    "Give clear, accurate, well-structured explanations with concise code examples "
    "and practical best practices."
)


def warn_if_missing_api_key() -> bool:
    """Prints a warning if GEMINI_API_KEY is missing or still a placeholder."""
    if not API_KEY or API_KEY == "YOUR_API_KEY":
        print(
            "[Warning] GEMINI_API_KEY is missing or using a placeholder. "
            "Set it in Day-08/.env or your environment to enable live AI responses."
        )
        return False
    return True
