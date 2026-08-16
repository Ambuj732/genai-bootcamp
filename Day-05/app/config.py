import os
from pathlib import Path
from dotenv import load_dotenv

# Base Directory: Parent directory of 'app/' (i.e. 'Day-05/')
BASE_DIR = Path(__file__).resolve().parent.parent

# Path to the .env file
ENV_PATH = BASE_DIR / ".env"

# Load environment variables from .env
load_dotenv(dotenv_path=ENV_PATH)

# Application Configuration Variables
APP_NAME: str = os.getenv("APP_NAME", "Default AI Application")
AUTHOR: str = os.getenv("AUTHOR", "Unknown Author")
MODEL: str = os.getenv("MODEL", "gpt-4o-mini")

# Directory Paths
LOGS_DIR: Path = BASE_DIR / "logs"
LOG_FILE: Path = LOGS_DIR / "app.log"
