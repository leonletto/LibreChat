# API Reference

Complete API documentation for the LibreChat Config TUI.

## Models (models.py)

### Endpoint
```python
@dataclass
class Endpoint:
    name: str                    # Endpoint name
    apiKey: str                  # Authentication key
    baseURL: str                 # Base URL
    models: ModelConfig          # Model configuration
    titleConvo: bool = False     # Title generation
    summarize: bool = False      # Summarization
    forcePrompt: bool = False    # Force prompt
```

### ModelConfig
```python
@dataclass
class ModelConfig:
    default: List[str]           # Default models
    fetch: bool = False          # Fetch models
```

## Config Parser (config_parser.py)

### ConfigParser Class

**`load_config(path: str) -> Dict`**
- Load configuration from YAML file
- Returns: Configuration dictionary
- Raises: FileNotFoundError, YAMLError

**`save_config(config: Dict, path: str) -> None`**
- Save configuration to YAML file
- Raises: IOError, YAMLError

**`get_endpoints() -> List[Endpoint]`**
- Get all configured endpoints
- Returns: List of Endpoint objects

**`add_endpoint(endpoint: Endpoint) -> None`**
- Add new endpoint
- Raises: ValueError if invalid

**`update_endpoint(name: str, endpoint: Endpoint) -> None`**
- Update existing endpoint
- Raises: ValueError if not found

**`delete_endpoint(name: str) -> None`**
- Delete endpoint by name
- Raises: ValueError if not found

**`validate_endpoint(endpoint: Endpoint) -> bool`**
- Validate endpoint configuration
- Returns: True if valid

## Forms (forms.py)

### TextInput
```python
class TextInput:
    def __init__(self, label: str, required: bool = False)
    def get_value() -> str
    def set_value(value: str) -> None
    def validate() -> bool
```

### PasswordInput
```python
class PasswordInput:
    def __init__(self, label: str, required: bool = False)
    def get_value() -> str
    def set_value(value: str) -> None
    def validate() -> bool
```

### CheckboxInput
```python
class CheckboxInput:
    def __init__(self, label: str)
    def get_value() -> bool
    def set_value(value: bool) -> None
```

### FormContainer
```python
class FormContainer:
    def __init__(self, title: str)
    def add_field(field: Input) -> None
    def get_values() -> Dict
    def validate() -> bool
    def render() -> None
```

## TUI App (tui_app.py)

### TUIApp Class

**`__init__(config_path: str)`**
- Initialize TUI application
- Parameters: Path to librechat.yaml

**`run() -> None`**
- Start the application
- Blocks until user quits

**`show_main_screen() -> None`**
- Display main endpoint list

**`show_add_screen() -> None`**
- Display add endpoint form

**`show_edit_screen(endpoint: Endpoint) -> None`**
- Display edit endpoint form

**`show_delete_screen(endpoint: Endpoint) -> None`**
- Display delete confirmation

**`test_connection(endpoint: Endpoint) -> bool`**
- Test endpoint connectivity
- Returns: True if successful

**`refresh_screen() -> None`**
- Refresh current screen display

## Main (main.py)

### Entry Point

**`main() -> None`**
- Application entry point
- Initializes and runs TUI

**`async_main() -> None`**
- Async event loop
- Handles async operations

## Exceptions

### ConfigError
```python
class ConfigError(Exception):
    """Configuration file error"""
```

### ValidationError
```python
class ValidationError(Exception):
    """Input validation error"""
```

### EndpointError
```python
class EndpointError(Exception):
    """Endpoint operation error"""
```

## Constants

```python
CONFIG_FILE = "librechat.yaml"
DEFAULT_TIMEOUT = 5.0
MAX_ENDPOINTS = 1000
MIN_TERMINAL_WIDTH = 80
MIN_TERMINAL_HEIGHT = 24
```

## Usage Examples

### Load Configuration
```python
from src.config_parser import ConfigParser

parser = ConfigParser()
config = parser.load_config("librechat.yaml")
endpoints = parser.get_endpoints()
```

### Add Endpoint
```python
from src.models import Endpoint, ModelConfig

endpoint = Endpoint(
    name="Ollama",
    apiKey="ollama",
    baseURL="http://localhost:11434/api",
    models=ModelConfig(default=["qwen2.5-coder:3b"])
)
parser.add_endpoint(endpoint)
parser.save_config(config, "librechat.yaml")
```

### Update Endpoint
```python
endpoint.baseURL = "http://new-url:11434/api"
parser.update_endpoint("Ollama", endpoint)
parser.save_config(config, "librechat.yaml")
```

### Delete Endpoint
```python
parser.delete_endpoint("Ollama")
parser.save_config(config, "librechat.yaml")
```

## Error Handling

All methods may raise exceptions. Always wrap calls in try-except:

```python
try:
    parser.add_endpoint(endpoint)
except ValidationError as e:
    print(f"Validation error: {e}")
except ConfigError as e:
    print(f"Config error: {e}")
```

---

For more details, see [ARCHITECTURE.md](ARCHITECTURE.md) or [USER_GUIDE.md](USER_GUIDE.md).

