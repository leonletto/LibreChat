"""
Utility functions for LibreChat Config TUI.

Provides helper functions for path handling, validation, and common operations.
"""

import os
from pathlib import Path
from typing import Optional, List
import re


def get_default_config_path() -> Path:
    """
    Get the default librechat.yaml path.

    Returns the parent directory's librechat.yaml by default.
    This allows the TUI to work as a standalone addon.

    Returns:
        Path: Path to librechat.yaml
    """
    # Get the parent directory of the project
    project_root = Path(__file__).parent.parent
    default_path = project_root.parent / "librechat.yaml"
    return default_path


def find_config_file(start_path: Optional[Path] = None) -> Optional[Path]:
    """
    Find librechat.yaml file starting from a path and going up.

    Args:
        start_path: Starting path to search from. Defaults to current directory.

    Returns:
        Path to librechat.yaml if found, None otherwise
    """
    if start_path is None:
        start_path = Path.cwd()

    current = Path(start_path).resolve()

    # Search up to 5 levels
    for _ in range(5):
        config_file = current / "librechat.yaml"
        if config_file.exists():
            return config_file
        if current.parent == current:  # Reached root
            break
        current = current.parent

    return None


def validate_yaml_path(path: str) -> Optional[Path]:
    """
    Validate and normalize a YAML file path.

    Args:
        path: Path string to validate

    Returns:
        Path object if valid, None otherwise
    """
    try:
        p = Path(path).expanduser().resolve()
        if p.exists() and p.suffix.lower() == ".yaml":
            return p
    except (ValueError, OSError):
        pass
    return None


def is_valid_endpoint_name(name: str) -> bool:
    """
    Validate endpoint name format.

    Args:
        name: Endpoint name to validate

    Returns:
        True if valid, False otherwise
    """
    if not name or not isinstance(name, str):
        return False
    if len(name) > 100:
        return False
    # Allow alphanumeric, spaces, hyphens, underscores
    return bool(re.match(r"^[a-zA-Z0-9\s\-_]+$", name))


def is_valid_url(url: str) -> bool:
    """
    Validate URL format.

    Args:
        url: URL to validate

    Returns:
        True if valid, False otherwise
    """
    if not url or not isinstance(url, str):
        return False
    # Simple URL validation
    url_pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(url_pattern, url, re.IGNORECASE))


def is_valid_api_key(key: str) -> bool:
    """
    Validate API key format (basic check).

    Args:
        key: API key to validate

    Returns:
        True if valid, False otherwise
    """
    if not key or not isinstance(key, str):
        return False
    # API keys are typically alphanumeric with some special chars
    return len(key) >= 3 and len(key) <= 500


def truncate_string(text: str, max_length: int = 50) -> str:
    """
    Truncate string to max length with ellipsis.

    Args:
        text: Text to truncate
        max_length: Maximum length

    Returns:
        Truncated string
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."


def format_error_message(error: Exception) -> str:
    """
    Format exception message for display.

    Args:
        error: Exception to format

    Returns:
        Formatted error message
    """
    error_type = type(error).__name__
    error_msg = str(error)
    return f"{error_type}: {error_msg}"

