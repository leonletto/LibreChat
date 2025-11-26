# LibreChat Config TUI

A **standalone** Terminal User Interface (TUI) for managing LibreChat endpoint configurations. Works with any `librechat.yaml` file - no dependencies on the LibreChat repository. Built with Python and the blessed library for a smooth, responsive terminal experience.

## ✨ Features

- **Standalone Addon** - No dependencies on LibreChat repository
- **View Endpoints** - Browse all configured endpoints in a clean list
- **Add Endpoints** - Create new endpoint configurations with validation
- **Edit Endpoints** - Modify existing endpoint settings
- **Delete Endpoints** - Remove endpoints from configuration
- **Test Connections** - Verify endpoint connectivity
- **Form Validation** - Real-time validation of input data
- **Data Persistence** - Automatic saving to YAML file
- **Keyboard Navigation** - Intuitive Tab/Shift+Tab navigation
- **Error Handling** - Clear error messages and recovery
- **File Selection** - Load any `librechat.yaml` file (coming soon)

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Installation

1. **Navigate to the project:**
   ```bash
   cd librechat_config_tui
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
python -m src.main
```

The application will:
1. Look for `librechat.yaml` in the parent directory (`../librechat.yaml`)
2. If not found, prompt you to select a file
3. Allow you to change the file at any time

Or if installed as a package:
```bash
librechat-config-tui
```

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `A` | Add new endpoint |
| `E` | Edit selected endpoint |
| `D` | Delete selected endpoint |
| `T` | Test endpoint connection |
| `↑/↓` | Navigate endpoints |
| `Tab` | Navigate form fields |
| `Shift+Tab` | Previous form field |
| `Enter` | Submit form |
| `Esc` | Cancel/Close form |
| `Q` | Quit application |

## 📖 Usage Guide

### Adding an Endpoint

1. Press `A` on the main screen
2. Fill in the form fields:
   - **Name:** Endpoint name (e.g., "Ollama Local")
   - **API Key:** Authentication key
   - **Base URL:** Endpoint URL (e.g., "http://localhost:11434/api")
   - **Models:** Comma-separated list of available models
   - **Title Conversations:** Enable/disable title generation
3. Press `Enter` to save or `Esc` to cancel

### Editing an Endpoint

1. Select an endpoint from the list
2. Press `E` to edit
3. Modify the fields as needed
4. Press `Enter` to save or `Esc` to cancel

### Deleting an Endpoint

1. Select an endpoint from the list
2. Press `D` to delete
3. Confirm the deletion

### Testing a Connection

1. Select an endpoint from the list
2. Press `T` to test
3. View the connection status

## 🔧 Configuration

The application reads and writes to any `librechat.yaml` file you specify.

### Default Behavior
- Looks for `librechat.yaml` in the parent directory (`../librechat.yaml`)
- If not found, prompts you to select a file
- Supports any valid LibreChat YAML configuration

### YAML Structure

```yaml
endpoints:
  - name: "Ollama Local"
    apiKey: "ollama"
    baseURL: "http://localhost:11434/api"
    models:
      default:
        - "qwen2.5-coder:3b"
    titleConvo: true
```

### File Selection (Coming Soon)
- File dialog to browse and select any `librechat.yaml`
- Change configuration file at runtime
- Support for multiple configuration files

## 🧪 Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_config_parser.py
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/

# Type checking
mypy src/

# Sort imports
isort src/ tests/
```

## 📁 Project Structure

```
librechat_config_tui/
├── src/
│   ├── main.py              # Entry point
│   ├── config_parser.py     # YAML management
│   ├── tui_app.py           # Main TUI
│   ├── forms.py             # Form components
│   ├── models.py            # Data models
│   └── utils.py             # Utilities
├── tests/
│   ├── test_config_parser.py
│   ├── test_forms.py
│   ├── test_tui_app.py
│   ├── test_integration.py
│   └── conftest.py
├── docs/                    # Documentation
├── requirements.txt
├── setup.py
└── README.md
```

## 📚 Documentation

- **[docs/QUICK_START.md](docs/QUICK_START.md)** - Get started in 5 minutes
- **[docs/USER_GUIDE.md](docs/USER_GUIDE.md)** - Complete user guide
- **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)** - System design
- **[docs/API_REFERENCE.md](docs/API_REFERENCE.md)** - API documentation
- **[docs/TESTING.md](docs/TESTING.md)** - Testing guide
- **[docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)** - Deployment guide

## 🔧 Dependencies

- **blessed** (1.20.0+) - Terminal UI library
- **PyYAML** (6.0+) - YAML parsing
- **Pydantic** (2.0+) - Data validation
- **pytest** (7.0+) - Testing framework

## ❓ Troubleshooting

### Application won't start
- Ensure Python 3.11+ is installed: `python --version`
- Check dependencies: `pip install -r requirements.txt`
- If no `librechat.yaml` found, you'll be prompted to select one

### Can't find librechat.yaml
- The app looks in the parent directory by default (`../librechat.yaml`)
- You can select a different file when prompted
- Specify the file path when running the application (coming soon)

### Can't save changes
- Check file permissions on the YAML file
- Ensure the file is not locked by another process
- Verify disk space is available
- Confirm you have write access to the directory

### Form navigation issues
- Use `Tab` to move to the next field
- Use `Shift+Tab` to move to the previous field
- Use arrow keys to navigate lists

## 📝 License

Part of the LibreChat project.

## 🤝 Support

For issues or questions, refer to the documentation in the `docs/` folder.

