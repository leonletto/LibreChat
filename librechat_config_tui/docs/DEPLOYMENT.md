# Deployment Guide

Guide for deploying the LibreChat Config TUI.

## Pre-Deployment Checklist

### Code Quality
- [ ] All tests pass: `pytest -v`
- [ ] Code formatted: `black src/ tests/`
- [ ] Linting passes: `flake8 src/ tests/`
- [ ] Type checking passes: `mypy src/`
- [ ] Coverage > 80%: `pytest --cov=src`

### Documentation
- [ ] README.md is complete
- [ ] API_REFERENCE.md is up-to-date
- [ ] ARCHITECTURE.md reflects current design
- [ ] USER_GUIDE.md is accurate
- [ ] TESTING.md is complete

### Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed
- [ ] Edge cases tested
- [ ] Error scenarios tested

### Configuration
- [ ] requirements.txt is complete
- [ ] setup.py is correct
- [ ] Python version specified (3.11+)
- [ ] All dependencies pinned to versions

## Installation

### System Requirements
- Python 3.11 or higher
- pip package manager
- 50MB disk space
- Terminal with 256 color support
- A `librechat.yaml` file (or the app will help you find one)

### Install Steps

1. **Clone/Download Project**
   ```bash
   cd librechat_config_tui
   ```

2. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Installation**
   ```bash
   python -m src.main --version
   ```

### Standalone Setup
The application is **completely standalone** and requires:
- No LibreChat repository
- No system-wide configuration
- Just Python 3.11+ and the dependencies in `requirements.txt`

## Running the Application

### Development
```bash
python -m src.main
```

### Production
```bash
python -m src.main
```

### As Package
```bash
pip install -e .
librechat-config-tui
```

### File Selection
The application will:
1. Look for `librechat.yaml` in the parent directory (`../librechat.yaml`)
2. If not found, prompt you to select a file
3. Allow you to change the file at any time during the session

## Configuration

### Default Behavior
- Looks for `librechat.yaml` in the parent directory (`../librechat.yaml`)
- If not found, prompts you to select a file
- Works with any valid LibreChat YAML configuration

### Environment Variables (Optional)
```bash
export LIBRECHAT_CONFIG_PATH="/path/to/librechat.yaml"
export LIBRECHAT_LOG_LEVEL="INFO"
```

### Configuration File
The application works with any `librechat.yaml` file you specify. It's completely standalone and doesn't require the LibreChat repository.

## Monitoring

### Logs
- Check application logs for errors
- Monitor file I/O operations
- Track performance metrics

### Health Checks
- Verify YAML file integrity
- Check file permissions
- Monitor disk space

## Troubleshooting

### Application Won't Start
1. Check Python version: `python --version`
2. Verify dependencies: `pip list`
3. Check librechat.yaml exists
4. Review error messages

### Performance Issues
1. Check system resources
2. Monitor file I/O
3. Profile application
4. Optimize hot paths

### File Permission Issues
1. Check file ownership
2. Verify permissions: `ls -la librechat.yaml`
3. Fix permissions: `chmod 644 librechat.yaml`

## Backup and Recovery

### Backup Strategy
1. Backup librechat.yaml before changes
2. Keep version history
3. Test restore procedures

### Recovery Procedure
1. Stop application
2. Restore backup
3. Verify file integrity
4. Restart application

## Updating

### Update Steps
1. Backup current installation
2. Pull latest code
3. Update dependencies: `pip install -r requirements.txt`
4. Run tests: `pytest`
5. Restart application

### Rollback
1. Stop application
2. Restore previous version
3. Restore backup of librechat.yaml
4. Restart application

## Performance Optimization

### Startup Time
- Target: < 2 seconds
- Optimize imports
- Cache parsed YAML

### Runtime Performance
- Target: < 100ms for operations
- Minimize file I/O
- Optimize screen updates

### Memory Usage
- Target: < 50MB
- Monitor memory leaks
- Optimize data structures

## Security

### File Permissions
```bash
chmod 600 librechat.yaml  # Read/write for owner only
chmod 755 librechat_config_tui/  # Execute for all
```

### API Key Protection
- Never log API keys
- Mask in UI
- Validate input
- Use secure storage

### Input Validation
- Validate all user input
- Sanitize file paths
- Check URL format
- Verify API key format

## Compatibility

### Python Versions
- Python 3.11 ✅
- Python 3.12 ✅
- Python 3.13 (if available) ✅

### Operating Systems
- Linux ✅
- macOS ✅
- Windows ✅

### Terminal Emulators
- Terminal.app ✅
- iTerm2 ✅
- xterm ✅
- Windows Terminal ✅

## Support

### Getting Help
1. Check [QUICK_START.md](QUICK_START.md)
2. Review [USER_GUIDE.md](USER_GUIDE.md)
3. Check [TESTING.md](TESTING.md)
4. Review [ARCHITECTURE.md](ARCHITECTURE.md)

### Reporting Issues
1. Describe the problem
2. Include error messages
3. Provide system information
4. Include steps to reproduce

## Maintenance

### Regular Tasks
- Monitor logs
- Check for updates
- Verify backups
- Test recovery procedures

### Scheduled Maintenance
- Weekly: Check logs
- Monthly: Update dependencies
- Quarterly: Full backup test
- Annually: Security audit

---

For more help, see [QUICK_START.md](QUICK_START.md) or [USER_GUIDE.md](USER_GUIDE.md).

