"""
Data models for LibreChat configuration using Pydantic.

Defines the structure of endpoints and model configurations
with validation and serialization support.
"""

from typing import Dict, List, Optional, Any
from pydantic import BaseModel, Field, field_validator


class ModelConfig(BaseModel):
    """Configuration for a specific model within an endpoint."""

    name: str = Field(..., description="Model name/identifier")
    display_name: Optional[str] = Field(None, description="Display name for UI")
    context_window: Optional[int] = Field(None, description="Context window size")
    max_tokens: Optional[int] = Field(None, description="Maximum tokens")

    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow additional fields from YAML

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return self.model_dump(exclude_none=True)


class Endpoint(BaseModel):
    """Configuration for a single endpoint."""

    name: str = Field(..., description="Endpoint name")
    api_key: Optional[str] = Field(None, alias="apiKey", description="API key")
    base_url: Optional[str] = Field(None, alias="baseURL", description="Base URL")
    models: Optional[Dict[str, List[str]]] = Field(
        None, description="Models by category"
    )
    title_convo: Optional[bool] = Field(
        None, alias="titleConvo", description="Enable conversation titling"
    )
    title_model: Optional[str] = Field(
        None, alias="titleModel", description="Model for titling"
    )
    model_display_order: Optional[List[str]] = Field(
        None, alias="modelDisplayOrder", description="Model display order"
    )
    fetch_on_startup: Optional[bool] = Field(
        None, alias="fetchOnStartup", description="Fetch models on startup"
    )
    headers: Optional[Dict[str, str]] = Field(None, description="Custom headers")
    custom_params: Optional[Dict[str, Any]] = Field(
        None, alias="customParams", description="Custom parameters"
    )

    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow additional fields from YAML
        populate_by_name = True  # Allow both snake_case and camelCase

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        """Validate endpoint name is not empty."""
        if not v or not v.strip():
            raise ValueError("Endpoint name cannot be empty")
        return v.strip()

    @field_validator("api_key")
    @classmethod
    def validate_api_key(cls, v: Optional[str]) -> Optional[str]:
        """Validate API key if provided."""
        if v is not None and not v.strip():
            return None
        return v

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary with camelCase keys."""
        data = self.model_dump(by_alias=True, exclude_none=True)
        return data

    def update_from_dict(self, data: Dict[str, Any]) -> None:
        """Update endpoint from dictionary."""
        for key, value in data.items():
            if hasattr(self, key):
                setattr(self, key, value)


class LibreChatConfig(BaseModel):
    """Root configuration model for librechat.yaml.

    The endpoints field is a dictionary where keys are endpoint types
    (e.g., 'custom', 'openAI') and values are lists of endpoint configs.
    """

    endpoints: Optional[Dict[str, List[Dict[str, Any]]]] = Field(
        None, description="Endpoints grouped by type"
    )
    version: Optional[str] = Field(None, description="Config version")
    debug: Optional[bool] = Field(None, description="Debug mode")

    class Config:
        """Pydantic config."""
        extra = "allow"  # Allow additional fields

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return self.model_dump(by_alias=True, exclude_none=True)

    def get_all_endpoints(self) -> List[Dict[str, Any]]:
        """Get all endpoints from all groups."""
        if not self.endpoints:
            return []
        all_endpoints = []
        for group_endpoints in self.endpoints.values():
            if isinstance(group_endpoints, list):
                all_endpoints.extend(group_endpoints)
        return all_endpoints

    def get_endpoint_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """Get endpoint by name from any group."""
        for endpoint in self.get_all_endpoints():
            if endpoint.get("name") == name:
                return endpoint
        return None

    def add_endpoint(self, endpoint: Dict[str, Any], group: str = "custom") -> None:
        """Add endpoint to specified group (default: 'custom')."""
        if self.endpoints is None:
            self.endpoints = {}
        if group not in self.endpoints:
            self.endpoints[group] = []
        self.endpoints[group].append(endpoint)

    def update_endpoint(self, name: str, endpoint: Dict[str, Any]) -> bool:
        """Update endpoint by name in any group. Returns True if updated."""
        if not self.endpoints:
            return False
        for group_endpoints in self.endpoints.values():
            if isinstance(group_endpoints, list):
                for i, ep in enumerate(group_endpoints):
                    if ep.get("name") == name:
                        group_endpoints[i] = endpoint
                        return True
        return False

    def remove_endpoint(self, name: str) -> bool:
        """Remove endpoint by name from any group. Returns True if removed."""
        if not self.endpoints:
            return False
        for group_endpoints in self.endpoints.values():
            if isinstance(group_endpoints, list):
                original_len = len(group_endpoints)
                group_endpoints[:] = [
                    e for e in group_endpoints if e.get("name") != name
                ]
                if len(group_endpoints) < original_len:
                    return True
        return False

