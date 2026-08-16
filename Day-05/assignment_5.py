import logging
import os
import sys
from pathlib import Path

# Add project root to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.settings import APP_VERSION, PORT, DEBUG
from app.config import LOGS_DIR, LOG_FILE

# ============================================================
# Assignment 5 - Python Project Setup, Logging & Environments
# ============================================================


# ------------------------------------------------------------
# 1. Verification of .gitignore
# ------------------------------------------------------------
def verify_gitignore():
    """
    Checks that .gitignore exists and contains the required ignore rules:
    venv/, logs/, .env, __pycache__/
    """
    gitignore_path = PROJECT_ROOT / ".gitignore"
    required_entries = ["venv/", "logs/", ".env", "__pycache__/"]

    print("--- 1. .gitignore Rules Verification ---")
    if gitignore_path.exists():
        content = gitignore_path.read_text(encoding="utf-8")
        for entry in required_entries:
            present = entry in content
            status = "FOUND" if present else "MISSING"
            print(f"  [{status}] Rule: {entry}")
    else:
        print("  [ERROR] .gitignore not found!")


# ------------------------------------------------------------
# 2. settings.py Import Verification
# ------------------------------------------------------------
def verify_settings():
    """
    Displays variables imported from settings.py.
    """
    print("\n--- 2. settings.py Imported Values ---")
    print(f"  APP_VERSION : {APP_VERSION}")
    print(f"  PORT        : {PORT}")
    print(f"  DEBUG       : {DEBUG}")


# ------------------------------------------------------------
# 3. Write INFO, WARNING, and ERROR logs to logs/app.log
# ------------------------------------------------------------
def demonstrate_logging():
    """
    Writes INFO, WARNING, and ERROR level logs into logs/app.log.
    """
    print("\n--- 3. Writing INFO, WARNING, ERROR logs to logs/app.log ---")
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    test_logger = logging.getLogger("Assignment5_Logger")
    test_logger.setLevel(logging.INFO)

    if not test_logger.handlers:
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        file_handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8")
        file_handler.setFormatter(formatter)
        test_logger.addHandler(file_handler)

    # Writing all 3 log levels
    test_logger.info("INFO Log: System components initialized successfully.")
    test_logger.warning("WARNING Log: API rate limit threshold reached 80%.")
    test_logger.error("ERROR Log: Failed to connect to secondary database replica.")

    print(f"  Successfully wrote INFO, WARNING, and ERROR logs to '{LOG_FILE.name}'!")


# ------------------------------------------------------------
# 4. requirements.txt Verification
# ------------------------------------------------------------
def verify_requirements():
    """
    Reads and displays dependencies from requirements.txt.
    """
    req_file = PROJECT_ROOT / "requirements.txt"
    print("\n--- 4. requirements.txt Content ---")
    if req_file.exists():
        print("  " + req_file.read_text(encoding="utf-8").strip())
    else:
        print("  [ERROR] requirements.txt not found!")


# ------------------------------------------------------------
# 5. Concept Explanations (2-3 Lines Each)
# ------------------------------------------------------------
CONCEPTS_EXPLANATION = {
    "Virtual Environment (venv)": (
        "An isolated Python environment that contains its own Python binary and independent set of packages. "
        "It prevents dependency version conflicts across multiple projects on the same machine."
    ),
    "pip": (
        "The standard package manager for Python used to find, install, upgrade, and uninstall packages "
        "from the Python Package Index (PyPI)."
    ),
    "requirements.txt": (
        "A text file that lists all external dependencies and exact versions required by a project. "
        "It enables other developers and deployment pipelines to reproduce identical environments via 'pip install -r requirements.txt'."
    ),
    ".env": (
        "A plain text configuration file used to store sensitive credentials (API keys, passwords) and environment-specific settings. "
        "It is loaded at runtime and kept out of version control for security."
    ),
    "logging": (
        "Python's built-in module for recording structured operational events, warnings, and errors during execution. "
        "Unlike print(), it supports severity levels (DEBUG, INFO, WARNING, ERROR, CRITICAL), timestamps, and output routing to files."
    )
}


# ============================================================
# Main Execution
# ============================================================
def main():
    print("=" * 60)
    print("Day 05 - Assignment Solutions Demonstration")
    print("=" * 60)

    verify_gitignore()
    verify_settings()
    demonstrate_logging()
    verify_requirements()

    print("\n" + "=" * 60)
    print("--- 5. Core Concepts Explained ---")
    print("=" * 60)
    for concept, explanation in CONCEPTS_EXPLANATION.items():
        print(f"\n* {concept}:")
        print(f"  {explanation}")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
