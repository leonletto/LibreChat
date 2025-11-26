"""
Unit tests for utility functions.
"""

import pytest
from pathlib import Path

from src.utils import (
    get_default_config_path,
    find_config_file,
    validate_yaml_path,
    is_valid_endpoint_name,
    is_valid_url,
    is_valid_api_key,
    truncate_string,
    format_error_message,
)


class TestPathFunctions:
    """Tests for path-related functions."""

    def test_get_default_config_path(self):
        """Test getting default config path."""
        path = get_default_config_path()
        assert isinstance(path, Path)
        assert path.name == "librechat.yaml"

    def test_find_config_file_not_found(self, temp_config_dir):
        """Test finding config file when not found."""
        result = find_config_file(temp_config_dir)
        assert result is None

    def test_find_config_file_found(self, temp_config_file):
        """Test finding config file when it exists."""
        result = find_config_file(temp_config_file.parent)
        assert result is not None
        assert result.name == "librechat.yaml"

    def test_validate_yaml_path_valid(self, temp_config_file):
        """Test validating valid YAML path."""
        result = validate_yaml_path(str(temp_config_file))
        assert result is not None
        assert result.exists()

    def test_validate_yaml_path_invalid_extension(self, temp_config_dir):
        """Test validating path with wrong extension."""
        txt_file = temp_config_dir / "test.txt"
        txt_file.write_text("test")
        result = validate_yaml_path(str(txt_file))
        assert result is None

    def test_validate_yaml_path_not_found(self):
        """Test validating non-existent path."""
        result = validate_yaml_path("/nonexistent/path/file.yaml")
        assert result is None


class TestValidationFunctions:
    """Tests for validation functions."""

    def test_is_valid_endpoint_name_valid(self):
        """Test valid endpoint names."""
        assert is_valid_endpoint_name("Ollama Local") is True
        assert is_valid_endpoint_name("OpenAI-API") is True
        assert is_valid_endpoint_name("test_endpoint") is True

    def test_is_valid_endpoint_name_invalid(self):
        """Test invalid endpoint names."""
        assert is_valid_endpoint_name("") is False
        assert is_valid_endpoint_name("Test@Invalid") is False
        assert is_valid_endpoint_name("x" * 101) is False
        assert is_valid_endpoint_name(None) is False

    def test_is_valid_url_valid(self):
        """Test valid URLs."""
        assert is_valid_url("http://localhost:8000") is True
        assert is_valid_url("https://api.openai.com/v1") is True
        assert is_valid_url("http://192.168.1.1:3000") is True

    def test_is_valid_url_invalid(self):
        """Test invalid URLs."""
        assert is_valid_url("") is False
        assert is_valid_url("not-a-url") is False
        assert is_valid_url("ftp://invalid.com") is False
        assert is_valid_url(None) is False

    def test_is_valid_api_key_valid(self):
        """Test valid API keys."""
        assert is_valid_api_key("sk-test-key-123") is True
        assert is_valid_api_key("abc123") is True

    def test_is_valid_api_key_invalid(self):
        """Test invalid API keys."""
        assert is_valid_api_key("") is False
        assert is_valid_api_key("ab") is False  # Too short
        assert is_valid_api_key(None) is False


class TestStringFunctions:
    """Tests for string utility functions."""

    def test_truncate_string_no_truncation(self):
        """Test truncating string that doesn't need it."""
        result = truncate_string("short", max_length=50)
        assert result == "short"

    def test_truncate_string_with_truncation(self):
        """Test truncating long string."""
        result = truncate_string("This is a very long string", max_length=10)
        assert len(result) == 10
        assert result.endswith("...")

    def test_format_error_message(self):
        """Test formatting error message."""
        error = ValueError("Test error")
        result = format_error_message(error)
        assert "ValueError" in result
        assert "Test error" in result

