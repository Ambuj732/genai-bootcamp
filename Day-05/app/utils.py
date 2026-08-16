import platform
import sys
from typing import Dict, Any


def format_header(title: str, width: int = 45) -> str:
    """
    Returns a formatted ASCII header banner.
    """
    border = "=" * width
    padding = (width - len(title)) // 2
    centered_title = " " * padding + title
    return f"\n{border}\n{centered_title}\n{border}"


def get_environment_metadata() -> Dict[str, Any]:
    """
    Collects runtime environment metadata for diagnostic logging.
    """
    return {
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "architecture": platform.architecture()[0]
    }
