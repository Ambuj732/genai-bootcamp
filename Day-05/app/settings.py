import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory: Day-05/
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

# Load environment variables
load_dotenv(dotenv_path=ENV_PATH)

# Settings Configuration Variables
APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
PORT: int = int(os.getenv("PORT", "8000"))
DEBUG: bool = os.getenv("DEBUG", "True").lower() in ("true", "1", "yes")
