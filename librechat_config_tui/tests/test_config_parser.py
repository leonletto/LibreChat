"""
Unit tests for ConfigParser.
"""

import pytest
from pathlib import Path

from src.config_parser import ConfigParser, ConfigParserError
from src.models import Endpoint


class TestConfigParser:
    """Tests for ConfigParser class."""

    def test_init_with_valid_file(self, config_parser):
        """Test initializing with valid config file."""
        assert config_parser.config_path.exists()
        assert len(config_parser.get_endpoints()) > 0

    def test_init_with_missing_file(self, temp_config_dir):
        """Test initializing with missing file."""
        missing_path = temp_config_dir / "nonexistent.yaml"
        with pytest.raises(ConfigParserError):
            ConfigParser(missing_path)

    def test_load_config(self, config_parser):
        """Test loading configuration."""
        endpoints = config_parser.get_endpoints()
        assert len(endpoints) == 3
        assert endpoints[0].get("name") == "Ollama Local"

    def test_get_endpoints(self, config_parser):
        """Test getting all endpoints."""
        endpoints = config_parser.get_endpoints()
        assert isinstance(endpoints, list)
        assert len(endpoints) > 0

    def test_get_endpoint_by_name(self, config_parser):
        """Test getting endpoint by name."""
        endpoint = config_parser.get_endpoint("Ollama Local")
        assert endpoint is not None
        assert endpoint.get("name") == "Ollama Local"

    def test_get_endpoint_not_found(self, config_parser):
        """Test getting non-existent endpoint."""
        endpoint = config_parser.get_endpoint("Non-existent")
        assert endpoint is None

    def test_add_endpoint(self, config_parser):
        """Test adding new endpoint."""
        initial_count = len(config_parser.get_endpoints())
        new_endpoint = {
            "name": "New Endpoint",
            "apiKey": "new-key",
            "baseURL": "http://new.local",
        }
        config_parser.add_endpoint(new_endpoint)
        assert len(config_parser.get_endpoints()) == initial_count + 1

    def test_update_endpoint(self, config_parser):
        """Test updating existing endpoint."""
        updated = {
            "name": "Ollama Local",
            "apiKey": "updated-key",
            "baseURL": "http://updated.local",
        }
        result = config_parser.update_endpoint("Ollama Local", updated)
        assert result is True
        endpoint = config_parser.get_endpoint("Ollama Local")
        assert endpoint.get("apiKey") == "updated-key"

    def test_update_endpoint_not_found(self, config_parser):
        """Test updating non-existent endpoint."""
        endpoint = {"name": "Non-existent", "apiKey": "key"}
        result = config_parser.update_endpoint("Non-existent", endpoint)
        assert result is False

    def test_delete_endpoint(self, config_parser):
        """Test deleting endpoint."""
        initial_count = len(config_parser.get_endpoints())
        result = config_parser.delete_endpoint("Ollama Local")
        assert result is True
        assert len(config_parser.get_endpoints()) == initial_count - 1

    def test_delete_endpoint_not_found(self, config_parser):
        """Test deleting non-existent endpoint."""
        result = config_parser.delete_endpoint("Non-existent")
        assert result is False

    def test_save_config(self, temp_config_file):
        """Test saving configuration."""
        parser = ConfigParser(temp_config_file)
        new_endpoint = {
            "name": "Saved Endpoint",
            "apiKey": "saved-key",
            "baseURL": "http://saved.local",
        }
        parser.add_endpoint(new_endpoint)
        parser.save()

        # Reload and verify
        parser2 = ConfigParser(temp_config_file)
        endpoint = parser2.get_endpoint("Saved Endpoint")
        assert endpoint is not None

    def test_set_config_path(self, config_parser, temp_config_file):
        """Test changing config path."""
        config_parser.set_config_path(temp_config_file)
        assert config_parser.config_path == temp_config_file

    def test_set_config_path_invalid(self, config_parser):
        """Test setting invalid config path."""
        with pytest.raises(ConfigParserError):
            config_parser.set_config_path(Path("/nonexistent/file.yaml"))

    def test_validate_config(self, config_parser):
        """Test validating configuration."""
        is_valid, errors = config_parser.validate()
        assert is_valid is True
        assert len(errors) == 0

    def test_validate_empty_config(self, temp_config_dir):
        """Test validating empty configuration."""
        empty_file = temp_config_dir / "empty.yaml"
        empty_file.write_text("endpoints:\n  custom: []")
        parser = ConfigParser(empty_file)
        is_valid, errors = parser.validate()
        assert is_valid is False
        assert len(errors) > 0

