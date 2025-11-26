"""
Unit tests for data models.
"""

import pytest
from pydantic import ValidationError

from src.models import Endpoint, ModelConfig, LibreChatConfig


class TestModelConfig:
    """Tests for ModelConfig model."""

    def test_create_model_config(self, sample_model_config):
        """Test creating a model config."""
        assert sample_model_config.name == "test-model"
        assert sample_model_config.display_name == "Test Model"
        assert sample_model_config.context_window == 4096

    def test_model_config_to_dict(self, sample_model_config):
        """Test converting model config to dict."""
        data = sample_model_config.to_dict()
        assert data["name"] == "test-model"
        assert data["display_name"] == "Test Model"

    def test_model_config_minimal(self):
        """Test creating minimal model config."""
        config = ModelConfig(name="minimal")
        assert config.name == "minimal"
        assert config.display_name is None


class TestEndpoint:
    """Tests for Endpoint model."""

    def test_create_endpoint(self, sample_endpoint):
        """Test creating an endpoint."""
        assert sample_endpoint.name == "Test Endpoint"
        assert sample_endpoint.api_key == "test-key-123"
        assert sample_endpoint.base_url == "http://localhost:8000"

    def test_endpoint_validation_empty_name(self):
        """Test endpoint name validation."""
        with pytest.raises(ValidationError):
            Endpoint(name="", api_key="key", base_url="http://localhost")

    def test_endpoint_camel_case_fields(self):
        """Test endpoint accepts camelCase fields."""
        endpoint = Endpoint(
            name="Test",
            apiKey="key",
            baseURL="http://localhost",
            titleConvo=True,
        )
        assert endpoint.api_key == "key"
        assert endpoint.base_url == "http://localhost"
        assert endpoint.title_convo is True

    def test_endpoint_to_dict_camel_case(self, sample_endpoint):
        """Test endpoint to_dict uses camelCase."""
        data = sample_endpoint.to_dict()
        assert "apiKey" in data
        assert "baseURL" in data
        assert "titleConvo" in data

    def test_endpoint_extra_fields(self):
        """Test endpoint allows extra fields."""
        endpoint = Endpoint(
            name="Test",
            custom_field="custom_value",
        )
        assert endpoint.name == "Test"


class TestLibreChatConfig:
    """Tests for LibreChatConfig model."""

    def test_create_empty_config(self, empty_config):
        """Test creating empty config."""
        assert empty_config.endpoints is None or len(empty_config.endpoints) == 0

    def test_add_endpoint(self, empty_config):
        """Test adding endpoint to config."""
        endpoint = {"name": "Test Endpoint", "apiKey": "key", "baseURL": "http://localhost"}
        empty_config.add_endpoint(endpoint)
        assert empty_config.endpoints is not None
        assert "custom" in empty_config.endpoints
        assert len(empty_config.endpoints["custom"]) == 1

    def test_get_endpoint_by_name(self, sample_config):
        """Test getting endpoint by name."""
        endpoint = sample_config.get_endpoint_by_name("Ollama Local")
        assert endpoint is not None
        assert endpoint.get("name") == "Ollama Local"

    def test_get_endpoint_not_found(self, sample_config):
        """Test getting non-existent endpoint."""
        endpoint = sample_config.get_endpoint_by_name("Non-existent")
        assert endpoint is None

    def test_remove_endpoint(self, sample_config):
        """Test removing endpoint."""
        all_endpoints = sample_config.get_all_endpoints()
        initial_count = len(all_endpoints)
        removed = sample_config.remove_endpoint("Ollama Local")
        assert removed is True
        assert len(sample_config.get_all_endpoints()) < initial_count

    def test_remove_endpoint_not_found(self, sample_config):
        """Test removing non-existent endpoint."""
        removed = sample_config.remove_endpoint("Non-existent")
        assert removed is False

    def test_config_to_dict(self, sample_config):
        """Test converting config to dict."""
        data = sample_config.to_dict()
        assert "endpoints" in data
        assert isinstance(data["endpoints"], dict)

