import sys
from pathlib import Path

# Add project root (Day-05) to sys.path to enable absolute imports from 'app'
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from app.config import APP_NAME, AUTHOR, MODEL, LOG_FILE
from app.settings import APP_VERSION, PORT, DEBUG
from app.logger import logger
from app.utils import format_header, get_environment_metadata


def start_application():
    """
    Main entry function to bootstrap the application,
    log INFO, WARNING, ERROR events, and display active configuration.
    """
    # 1. Write INFO log
    logger.info("Application Started")
    logger.info(f"Loaded Configuration: App='{APP_NAME}', Author='{AUTHOR}', Model='{MODEL}'")
    logger.info(f"Settings Applied: Version='{APP_VERSION}', Port={PORT}, Debug={DEBUG}")

    # 2. Write WARNING log (e.g. Debug mode enabled in environment)
    if DEBUG:
        logger.warning("Running in DEBUG mode! Disable DEBUG in production.")

    # 3. Write ERROR log (e.g. Simulated non-fatal runtime error event)
    try:
        # Simulate a potential error scenario
        simulated_key = None
        if simulated_key is None:
            raise KeyError("Optional API key 'OPENAI_API_KEY' not found in environment, falling back to mock provider.")
    except KeyError as err:
        logger.error(f"Handled Exception: {err}")

    # 4. Print User-Facing Banner & Configuration Values
    print(format_header("AI CONFIGURATION MANAGER"))
    print(f"[*] Application Status : Application Started")
    print(f"[*] App Name           : {APP_NAME}")
    print(f"[*] Author             : {AUTHOR}")
    print(f"[*] Model              : {MODEL}")
    print(f"[*] App Version        : v{APP_VERSION}")
    print(f"[*] Server Port        : {PORT}")
    print(f"[*] Debug Mode         : {DEBUG}")
    print(f"[*] Log File Location  : {LOG_FILE}")
    print("=" * 45)

    # 5. Diagnostic system info
    metadata = get_environment_metadata()
    logger.info(f"System Metadata: Python={metadata['python_version']} | Platform={metadata['platform']}")
    logger.info("Application startup & logging demonstration completed.\n")


def main():
    start_application()


if __name__ == "__main__":
    main()
