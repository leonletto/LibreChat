# Architecture

System design and architecture of the LibreChat Config TUI.

## Overview

The LibreChat Config TUI is built with a modular architecture consisting of:
- **Models** - Data structures for endpoints
- **Config Parser** - YAML file management
- **Forms** - User input components
- **TUI App** - Main application logic
- **Main** - Entry point and event loop

## Module Structure

```
src/
├── main.py              # Entry point, async event loop
├── config_parser.py     # YAML loading/saving
├── models.py            # Pydantic data models
├── forms.py             # Form components
├── tui_app.py           # Main TUI application
└── utils.py             # Utility functions
```

## Data Flow

### Add Endpoint Flow
```
User Input (Form)
    ↓
Form Validation (Pydantic)
    ↓
ConfigParser.add_endpoint()
    ↓
YAML File Update
    ↓
Screen Refresh
```

### Edit Endpoint Flow
```
Select Endpoint
    ↓
Load Endpoint Data
    ↓
Display Form (Pre-populated)
    ↓
User Modifies Fields
    ↓
Form Validation
    ↓
ConfigParser.update_endpoint()
    ↓
YAML File Update
    ↓
Screen Refresh
```

### Delete Endpoint Flow
```
Select Endpoint
    ↓
Confirm Deletion
    ↓
ConfigParser.delete_endpoint()
    ↓
YAML File Update
    ↓
Screen Refresh
```

## Core Components

### Models (models.py)
Pydantic dataclasses for type-safe data handling:
- `Endpoint` - Single endpoint configuration
- `ModelConfig` - Model configuration
- `EndpointConfig` - Full configuration

### Config Parser (config_parser.py)
Manages YAML file operations:
- `load_config()` - Load from YAML
- `save_config()` - Save to YAML
- `add_endpoint()` - Add new endpoint
- `update_endpoint()` - Modify endpoint
- `delete_endpoint()` - Remove endpoint
- `get_endpoints()` - Retrieve all endpoints

### Forms (forms.py)
User input components:
- `TextInput` - Text field
- `PasswordInput` - Masked text field
- `CheckboxInput` - Toggle field
- `FormContainer` - Form wrapper

### TUI App (tui_app.py)
Main application logic:
- Screen management
- Event handling
- State management
- Rendering

### Main (main.py)
Entry point:
- Async event loop
- Application initialization
- Error handling

## State Management

The application maintains state for:
- Current screen (main, add, edit, delete)
- Selected endpoint
- Form data
- Error messages
- Loading status

## Event Handling

### Keyboard Events
- Arrow keys - Navigation
- Tab/Shift+Tab - Form navigation
- Enter - Submit
- Esc - Cancel
- A/E/D/T/Q - Actions

### Screen Events
- Resize - Reflow layout
- Focus - Update display
- Blur - Save state

## Error Handling

### Validation Errors
- Form validation via Pydantic
- User-friendly error messages
- Field-level error display

### File Errors
- YAML parsing errors
- File permission errors
- Disk space errors

### Connection Errors
- Network timeouts
- Invalid endpoints
- Authentication failures

## Performance Considerations

### Optimization
- Lazy loading of endpoints
- Efficient screen updates
- Minimal file I/O
- Caching of parsed YAML

### Scalability
- Handles 100+ endpoints
- Responsive UI with large configs
- Efficient memory usage

## Security

### Data Protection
- API keys masked in UI
- No sensitive data in logs
- Secure file permissions
- Input validation

### Input Validation
- URL format validation
- API key format validation
- Model name validation
- Name validation

## Testing Strategy

### Unit Tests
- Model validation
- Config parser operations
- Form validation
- Utility functions

### Integration Tests
- Full CRUD workflows
- File I/O operations
- Error scenarios
- Edge cases

### Manual Testing
- UI responsiveness
- Keyboard navigation
- Form submission
- Error recovery

## Dependencies

- **blessed** - Terminal UI rendering
- **PyYAML** - YAML parsing
- **Pydantic** - Data validation
- **pytest** - Testing framework

## Future Enhancements

- Import/export functionality
- Endpoint grouping
- Configuration templates
- Advanced testing options
- Endpoint history/versioning

---

For implementation details, see [API_REFERENCE.md](API_REFERENCE.md).

