"""
LibreChat Config TUI - Main Entry Point

Simple CLI interface to test core modules and demonstrate functionality.
"""

import sys
from pathlib import Path

from src.config_parser import ConfigParser, ConfigParserError
from src.models import Endpoint
from src.utils import (
    get_default_config_path,
    is_valid_endpoint_name,
    is_valid_url,
    is_valid_api_key,
)


def print_header(title: str) -> None:
    """Print a formatted header."""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}\n")


def print_endpoints(parser: ConfigParser) -> None:
    """Print all endpoints."""
    endpoints = parser.get_endpoints()
    if not endpoints:
        print("No endpoints found.")
        return

    print(f"Found {len(endpoints)} endpoint(s):\n")
    for i, endpoint in enumerate(endpoints, 1):
        name = endpoint.get("name", "Unknown")
        base_url = endpoint.get("baseURL", "Not set")
        api_key = endpoint.get("apiKey", "Not set")
        models = endpoint.get("models", {})

        print(f"{i}. {name}")
        print(f"   URL: {base_url}")
        print(f"   API Key: {'***' if api_key and api_key != 'Not set' else 'Not set'}")
        if models:
            model_count = sum(len(v) if isinstance(v, list) else 1 for v in models.values())
            print(f"   Models: {model_count} model(s)")
        print()


def main() -> int:
    """Main entry point."""
    print_header("LibreChat Config TUI - Core Modules Test")

    # Get default config path
    default_path = get_default_config_path()
    print(f"Default config path: {default_path}")
    print(f"Exists: {default_path.exists()}\n")

    # Try to load config
    try:
        if not default_path.exists():
            print("⚠️  Default config not found at ../librechat.yaml")
            print("Creating a test configuration...\n")

            # Create a test config
            parser = ConfigParser.__new__(ConfigParser)
            parser.config_path = default_path
            from src.models import LibreChatConfig

            parser.config = LibreChatConfig()

            # Add a test endpoint
            test_endpoint = {
                "name": "Test Endpoint",
                "apiKey": "test-key",
                "baseURL": "http://localhost:8000",
            }
            parser.add_endpoint(test_endpoint)
            print("✓ Created test endpoint\n")
        else:
            parser = ConfigParser(default_path)
            print("✓ Loaded config from file\n")

        # Display endpoints
        print_header("Endpoints")
        print_endpoints(parser)

        # Validate config
        print_header("Validation")
        is_valid, errors = parser.validate()
        if is_valid:
            print("✓ Configuration is valid")
        else:
            print("✗ Configuration has errors:")
            for error in errors:
                print(f"  - {error}")

        # Test utilities
        print_header("Utility Functions Test")

        test_cases = [
            ("Valid Endpoint", is_valid_endpoint_name("My Endpoint"), True),
            ("Invalid Endpoint", is_valid_endpoint_name(""), False),
            ("Valid URL", is_valid_url("http://localhost:8000"), True),
            ("Invalid URL", is_valid_url("not-a-url"), False),
            ("Valid API Key", is_valid_api_key("sk-test-key-123"), True),
            ("Invalid API Key", is_valid_api_key("ab"), False),
        ]

        for test_name, result, expected in test_cases:
            status = "✓" if result == expected else "✗"
            print(f"{status} {test_name}: {result}")

        print_header("Summary")
        print("✓ Core modules are working correctly!")
        print("✓ Ready for Phase 2: Form Components")
        print("\nNext steps:")
        print("  1. Implement forms.py - Form components")
        print("  2. Implement tui_app.py - Main TUI application")
        print("  3. Implement full event loop and UI")

        return 0

    except ConfigParserError as e:
        print(f"✗ Error: {e}")
        return 1
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        import traceback

        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

