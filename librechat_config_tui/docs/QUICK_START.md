# Quick Start Guide

Get the LibreChat Config TUI up and running in 5 minutes.

## Installation

### 1. Prerequisites
- Python 3.11 or higher
- pip package manager
- A `librechat.yaml` file (or the app will help you find one)

### 2. Install Dependencies

```bash
cd librechat_config_tui
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python -m src.main
```

The application will:
- Look for `librechat.yaml` in the parent directory (`../librechat.yaml`)
- If not found, prompt you to select a file
- Allow you to change the file at any time

## First Steps

### Main Screen
When you start the application, you'll see:
- List of configured endpoints
- Keyboard shortcuts
- Status bar

### Add Your First Endpoint

1. Press `A` to add a new endpoint
2. Fill in the form:
   - **Name:** Give it a descriptive name
   - **API Key:** Your authentication key
   - **Base URL:** The endpoint URL
   - **Models:** Comma-separated list of models
3. Press `Enter` to save

### Edit an Endpoint

1. Select an endpoint from the list (use arrow keys)
2. Press `E` to edit
3. Modify the fields
4. Press `Enter` to save

### Delete an Endpoint

1. Select an endpoint
2. Press `D` to delete
3. Confirm the deletion

### Test a Connection

1. Select an endpoint
2. Press `T` to test
3. View the connection status

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `A` | Add endpoint |
| `E` | Edit endpoint |
| `D` | Delete endpoint |
| `T` | Test connection |
| `↑/↓` | Navigate list |
| `Tab` | Next field |
| `Shift+Tab` | Previous field |
| `Enter` | Submit |
| `Esc` | Cancel |
| `Q` | Quit |

## Common Tasks

### Add Multiple Endpoints

1. Press `A`
2. Fill in the form
3. Press `Enter`
4. Repeat

### Modify Endpoint Settings

1. Select endpoint
2. Press `E`
3. Change fields
4. Press `Enter`

### Remove Old Endpoints

1. Select endpoint
2. Press `D`
3. Confirm

## Troubleshooting

### Application won't start
```bash
# Check Python version
python --version  # Should be 3.11+

# Reinstall dependencies
pip install -r requirements.txt
```

### Can't save changes
- Check file permissions: `ls -la librechat.yaml`
- Ensure file is not locked by another process
- Verify disk space is available

### Form navigation not working
- Use `Tab` to move between fields
- Use arrow keys to navigate lists
- Press `Esc` to cancel

## Next Steps

- Read [USER_GUIDE.md](USER_GUIDE.md) for detailed usage
- Check [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
- Review [TESTING.md](TESTING.md) to run tests

## Need Help?

- Check the [USER_GUIDE.md](USER_GUIDE.md)
- Review [API_REFERENCE.md](API_REFERENCE.md)
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for advanced setup

---

**Ready to go!** Start with `python -m src.main` and begin managing your endpoints.

