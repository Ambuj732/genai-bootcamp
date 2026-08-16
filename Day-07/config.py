import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory of Day-07
BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"

# Load environment variables from .env
load_dotenv(dotenv_path=ENV_PATH)

# Fetch API configuration
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-flash-latest")

if not API_KEY or API_KEY == "YOUR_API_KEY":
    print("[Warning] GEMINI_API_KEY is missing or using placeholder in .env file.")
