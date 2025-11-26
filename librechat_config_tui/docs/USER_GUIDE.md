# User Guide

Complete guide to using the LibreChat Config TUI.

## Overview

The LibreChat Config TUI is a **standalone** terminal application for managing endpoint configurations in any `librechat.yaml` file. It provides a user-friendly interface for CRUD operations on endpoints and works independently of the LibreChat repository.

## Getting Started

### First Run
When you run the application for the first time:
1. It looks for `librechat.yaml` in the parent directory (`../librechat.yaml`)
2. If found, it loads that file
3. If not found, it prompts you to select a file
4. You can change the file at any time during the session

## Main Screen

The main screen displays:
- **Endpoint List** - All configured endpoints
- **Status Bar** - Current mode and information
- **Help Text** - Available keyboard shortcuts

### Navigation

- **Arrow Up/Down** - Move between endpoints
- **Page Up/Down** - Scroll through list
- **Home/End** - Jump to first/last endpoint

## Adding Endpoints

### Step 1: Open Add Form
Press `A` on the main screen to open the add endpoint form.

### Step 2: Fill Form Fields

**Name** (Required)
- Display name for the endpoint
- Example: "Ollama Local", "OpenAI API"

**API Key** (Required)
- Authentication key for the endpoint
- Displayed as masked input for security
- Example: "sk-...", "ollama"

**Base URL** (Required)
- Full URL to the endpoint
- Example: "http://localhost:11434/api"
- Example: "https://api.openai.com/v1"

**Models** (Optional)
- Comma-separated list of available models
- Example: "gpt-4, gpt-3.5-turbo"
- Example: "qwen2.5-coder:3b, llama2"

**Title Conversations** (Optional)
- Enable/disable automatic title generation
- Toggle with Space key

### Step 3: Save or Cancel
- Press `Enter` to save
- Press `Esc` to cancel

## Editing Endpoints

### Step 1: Select Endpoint
Use arrow keys to select the endpoint you want to edit.

### Step 2: Open Edit Form
Press `E` to open the edit form with current values pre-populated.

### Step 3: Modify Fields
- Use `Tab` to move to next field
- Use `Shift+Tab` to move to previous field
- Edit the values as needed

### Step 4: Save or Cancel
- Press `Enter` to save changes
- Press `Esc` to discard changes

## Deleting Endpoints

### Step 1: Select Endpoint
Use arrow keys to select the endpoint to delete.

### Step 2: Delete
Press `D` to delete the endpoint.

### Step 3: Confirm
Confirm the deletion when prompted.

## Testing Connections

### Step 1: Select Endpoint
Use arrow keys to select the endpoint to test.

### Step 2: Test
Press `T` to test the connection.

### Step 3: View Results
The test results will be displayed:
- ✅ Connection successful
- ❌ Connection failed
- Error message if applicable

## Form Navigation

### Moving Between Fields
- **Tab** - Move to next field
- **Shift+Tab** - Move to previous field
- **Arrow Keys** - Navigate within text fields

### Editing Text Fields
- Type to enter text
- Use arrow keys to move cursor
- Use Backspace to delete
- Use Delete to remove character

### Checkboxes
- **Space** - Toggle checkbox
- **Tab** - Move to next field

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `A` | Add new endpoint |
| `E` | Edit selected endpoint |
| `D` | Delete selected endpoint |
| `T` | Test endpoint connection |
| `R` | Refresh endpoint list |
| `↑/↓` | Navigate endpoints |
| `Tab` | Next form field |
| `Shift+Tab` | Previous form field |
| `Enter` | Submit form |
| `Esc` | Cancel/Close form |
| `Q` | Quit application |

## Configuration File

The application reads and writes to `librechat.yaml` in the LibreChat root directory.

### Endpoint Structure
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

## Error Handling

### Common Errors

**"Cannot read librechat.yaml"**
- Ensure file exists in LibreChat root
- Check file permissions
- Verify YAML syntax

**"Cannot save changes"**
- Check file permissions
- Ensure file is not locked
- Verify disk space

**"Invalid endpoint configuration"**
- Check required fields are filled
- Verify URL format
- Check API key format

## Tips and Tricks

### Efficient Navigation
- Use arrow keys to quickly navigate endpoints
- Use Tab to move through form fields
- Use Esc to quickly cancel forms

### Data Entry
- API keys are masked for security
- Models can be comma-separated
- URLs should include protocol (http/https)

### Backup
- The application automatically backs up before saving
- Check git history for previous versions

## Troubleshooting

### Application won't start
1. Check Python version: `python --version`
2. Reinstall dependencies: `pip install -r requirements.txt`
3. Check librechat.yaml exists

### Can't edit endpoints
1. Ensure endpoint is selected
2. Check file permissions
3. Verify YAML syntax

### Changes not saving
1. Check disk space
2. Verify file permissions
3. Check for file locks

## Next Steps

- Read [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
- Check [TESTING.md](TESTING.md) to run tests
- Review [API_REFERENCE.md](API_REFERENCE.md) for technical details

---

For more help, see [QUICK_START.md](QUICK_START.md) or [DEPLOYMENT.md](DEPLOYMENT.md).

