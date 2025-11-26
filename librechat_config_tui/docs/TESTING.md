# Testing Guide

Complete guide to testing the LibreChat Config TUI.

## Running Tests

### All Tests
```bash
pytest
```

### Verbose Output
```bash
pytest -v
```

### With Coverage
```bash
pytest --cov=src --cov-report=html
```

### Specific Test File
```bash
pytest tests/test_config_parser.py -v
```

### Specific Test
```bash
pytest tests/test_config_parser.py::test_load_config -v
```

### Watch Mode
```bash
pytest-watch
```

## Test Structure

```
tests/
├── test_config_parser.py    # Config parser tests
├── test_forms.py            # Form component tests
├── test_tui_app.py          # TUI application tests
├── test_integration.py      # Integration tests
├── conftest.py              # Pytest fixtures
└── fixtures/
    └── test-librechat.yaml  # Test data
```

## Test Categories

### Unit Tests
Test individual components in isolation:
- Model validation
- Config parser operations
- Form validation
- Utility functions

### Integration Tests
Test component interactions:
- Full CRUD workflows
- File I/O operations
- Error scenarios
- Edge cases

### Manual Tests
Test user interactions:
- Keyboard navigation
- Form submission
- Screen rendering
- Error recovery

## Writing Tests

### Basic Test Structure
```python
def test_add_endpoint():
    parser = ConfigParser()
    endpoint = Endpoint(...)
    parser.add_endpoint(endpoint)
    assert len(parser.get_endpoints()) == 1
```

### Using Fixtures
```python
def test_with_fixture(config_parser):
    endpoints = config_parser.get_endpoints()
    assert len(endpoints) > 0
```

### Testing Exceptions
```python
def test_invalid_endpoint():
    parser = ConfigParser()
    with pytest.raises(ValidationError):
        parser.add_endpoint(invalid_endpoint)
```

## Test Fixtures

### config_parser
Provides a ConfigParser instance with test data.

### temp_config
Provides a temporary config file for testing.

### sample_endpoint
Provides a sample Endpoint object.

## Coverage Goals

- **Overall:** > 80%
- **Models:** 100%
- **Config Parser:** 95%
- **Forms:** 90%
- **TUI App:** 85%

## Continuous Integration

Tests run automatically on:
- Pull requests
- Commits to main
- Scheduled daily runs

## Performance Testing

### Load Testing
```bash
pytest tests/test_performance.py -v
```

### Memory Testing
```bash
pytest tests/test_memory.py -v
```

## Debugging Tests

### Print Debugging
```python
def test_something():
    result = function()
    print(f"Result: {result}")
    assert result == expected
```

### Pytest Debugging
```bash
pytest -v -s tests/test_file.py
```

### Interactive Debugging
```bash
pytest --pdb tests/test_file.py
```

## Common Issues

### Import Errors
- Ensure src/ is in PYTHONPATH
- Check __init__.py files exist
- Verify imports are correct

### Fixture Errors
- Check fixture names match
- Verify fixture scope
- Check fixture dependencies

### Assertion Errors
- Use descriptive assertions
- Check expected vs actual
- Use pytest output for debugging

## Best Practices

### Test Naming
- Use descriptive names
- Start with `test_`
- Include what is being tested

### Test Organization
- Group related tests
- Use test classes for organization
- Keep tests focused

### Test Data
- Use fixtures for common data
- Keep test data minimal
- Use realistic data

### Assertions
- Use specific assertions
- Include error messages
- Test one thing per test

## Mocking

### Mock External Services
```python
from unittest.mock import patch

@patch('requests.get')
def test_connection(mock_get):
    mock_get.return_value.status_code = 200
    result = test_connection(endpoint)
    assert result is True
```

### Mock File Operations
```python
@patch('builtins.open', create=True)
def test_save_config(mock_open):
    parser.save_config(config, "test.yaml")
    mock_open.assert_called_once()
```

## Test Maintenance

### Updating Tests
- Update when code changes
- Keep tests in sync with implementation
- Review test coverage

### Removing Tests
- Remove obsolete tests
- Consolidate duplicate tests
- Keep test suite lean

### Adding Tests
- Add tests for new features
- Add tests for bug fixes
- Maintain coverage goals

## Troubleshooting

### Tests Won't Run
1. Check Python version: `python --version`
2. Install dependencies: `pip install -r requirements.txt`
3. Check test file syntax

### Tests Fail
1. Read error message carefully
2. Check test data
3. Debug with print statements
4. Use pytest --pdb for interactive debugging

### Coverage Issues
1. Run coverage report: `pytest --cov=src`
2. Identify uncovered lines
3. Add tests for uncovered code

---

For more help, see [QUICK_START.md](QUICK_START.md) or [ARCHITECTURE.md](ARCHITECTURE.md).

