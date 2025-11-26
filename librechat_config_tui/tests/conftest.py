"""
Pytest configuration and fixtures for LibreChat Config TUI tests.
"""

import pytest
import tempfile
from pathlib import Path
import shutil

from src.models import Endpoint, ModelConfig, LibreChatConfig
from src.config_parser import ConfigParser


@pytest.fixture
def test_fixtures_dir() -> Path:
    """Get path to test fixtures directory."""
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def test_config_path(test_fixtures_dir) -> Path:
    """Get path to test librechat.yaml."""
    return test_fixtures_dir / "test-librechat.yaml"


@pytest.fixture
def temp_config_dir():
    """Create a temporary directory for config files."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    # Cleanup
    shutil.rmtree(temp_dir, ignore_errors=True)


@pytest.fixture
def temp_config_file(temp_config_dir):
    """Create a temporary config file."""
    config_file = temp_config_dir / "librechat.yaml"
    config_file.write_text(
        """
endpoints:
  custom:
    - name: "Test Endpoint"
      apiKey: "test-key"
      baseURL: "http://localhost:8000"
      models:
        default:
          - "test-model"
"""
    )
    return config_file


@pytest.fixture
def config_parser(test_config_path) -> ConfigParser:
    """Create a ConfigParser instance with test data."""
    return ConfigParser(test_config_path)


@pytest.fixture
def sample_endpoint() -> Endpoint:
    """Create a sample endpoint for testing."""
    return Endpoint(
        name="Test Endpoint",
        api_key="test-key-123",
        base_url="http://localhost:8000",
        models={"default": ["test-model-1", "test-model-2"]},
        title_convo=True,
    )


@pytest.fixture
def sample_model_config() -> ModelConfig:
    """Create a sample model config for testing."""
    return ModelConfig(
        name="test-model",
        display_name="Test Model",
        context_window=4096,
        max_tokens=2048,
    )


@pytest.fixture
def empty_config() -> LibreChatConfig:
    """Create an empty configuration."""
    return LibreChatConfig()


@pytest.fixture
def sample_config(test_config_path) -> LibreChatConfig:
    """Create a sample configuration from test file."""
    parser = ConfigParser(test_config_path)
    return parser.config

