"""
Configuration parser for LibreChat YAML files.

Handles loading, parsing, validating, and saving librechat.yaml configurations.
"""

from pathlib import Path
from typing import Optional, Dict, Any
import yaml
from pydantic import ValidationError

from .models import LibreChatConfig
from typing import List
from .utils import get_default_config_path, validate_yaml_path


class ConfigParserError(Exception):
    """Base exception for config parser errors."""

    pass


class ConfigParser:
    """Parser for LibreChat configuration files."""

    def __init__(self, config_path: Optional[Path] = None):
        """
        Initialize config parser.

        Args:
            config_path: Path to librechat.yaml. If None, uses default.

        Raises:
            ConfigParserError: If config file not found or invalid
        """
        if config_path is None:
            config_path = get_default_config_path()

        self.config_path = Path(config_path)
        self.config: LibreChatConfig = LibreChatConfig()

        if self.config_path.exists():
            self.load()
        else:
            raise ConfigParserError(
                f"Configuration file not found: {self.config_path}"
            )

    def load(self) -> None:
        """
        Load configuration from YAML file.

        Raises:
            ConfigParserError: If file cannot be read or parsed
        """
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f) or {}

            # Validate with Pydantic
            self.config = LibreChatConfig(**data)
        except yaml.YAMLError as e:
            raise ConfigParserError(f"Invalid YAML: {e}")
        except ValidationError as e:
            raise ConfigParserError(f"Invalid configuration: {e}")
        except IOError as e:
            raise ConfigParserError(f"Cannot read file: {e}")

    def save(self) -> None:
        """
        Save configuration to YAML file.

        Raises:
            ConfigParserError: If file cannot be written
        """
        try:
            # Ensure parent directory exists
            self.config_path.parent.mkdir(parents=True, exist_ok=True)

            data = self.config.to_dict()
            with open(self.config_path, "w", encoding="utf-8") as f:
                yaml.dump(data, f, default_flow_style=False, sort_keys=False)
        except IOError as e:
            raise ConfigParserError(f"Cannot write file: {e}")
        except Exception as e:
            raise ConfigParserError(f"Error saving configuration: {e}")

    def get_endpoints(self) -> List[Dict[str, Any]]:
        """Get all endpoints from all groups."""
        return self.config.get_all_endpoints()

    def get_endpoint(self, name: str) -> Optional[Dict[str, Any]]:
        """Get endpoint by name."""
        return self.config.get_endpoint_by_name(name)

    def add_endpoint(self, endpoint: Dict[str, Any], group: str = "custom") -> None:
        """Add new endpoint to specified group."""
        self.config.add_endpoint(endpoint, group)

    def update_endpoint(self, name: str, endpoint: Dict[str, Any]) -> bool:
        """
        Update existing endpoint.

        Args:
            name: Current endpoint name
            endpoint: Updated endpoint

        Returns:
            True if updated, False if not found
        """
        return self.config.update_endpoint(name, endpoint)

    def delete_endpoint(self, name: str) -> bool:
        """
        Delete endpoint by name.

        Returns:
            True if deleted, False if not found
        """
        return self.config.remove_endpoint(name)

    def set_config_path(self, path: Path) -> None:
        """
        Change the configuration file path.

        Args:
            path: New path to librechat.yaml

        Raises:
            ConfigParserError: If path is invalid
        """
        if not path.exists():
            raise ConfigParserError(f"File not found: {path}")
        if path.suffix.lower() != ".yaml":
            raise ConfigParserError(f"File must be .yaml: {path}")

        self.config_path = path
        self.load()

    def validate(self) -> tuple[bool, list[str]]:
        """
        Validate current configuration.

        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []

        if not self.config.endpoints:
            errors.append("No endpoints configured")
            return False, errors

        all_endpoints = self.config.get_all_endpoints()
        if not all_endpoints:
            errors.append("No endpoints found in any group")
            return False, errors

        for endpoint in all_endpoints:
            if not endpoint.get("name"):
                errors.append("Endpoint missing name")
            if not endpoint.get("baseURL"):
                errors.append(f"Endpoint '{endpoint.get('name')}' missing baseURL")

        return len(errors) == 0, errors

