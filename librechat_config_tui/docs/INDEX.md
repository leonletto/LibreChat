# Documentation Index

Complete guide to the LibreChat Config TUI documentation.

## Quick Navigation

### 🚀 Getting Started
- **[QUICK_START.md](QUICK_START.md)** - Get up and running in 5 minutes
- **[USER_GUIDE.md](USER_GUIDE.md)** - Complete user guide with examples

### 🏗️ Technical Documentation
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design and architecture
- **[API_REFERENCE.md](API_REFERENCE.md)** - Complete API documentation
- **[TESTING.md](TESTING.md)** - Testing guide and procedures

### 📦 Deployment & Operations
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Installation and deployment guide

## Documentation by Role

### For Users
1. Start with [QUICK_START.md](QUICK_START.md) (5 min)
2. Read [USER_GUIDE.md](USER_GUIDE.md) (15 min)
3. Reference [QUICK_START.md](QUICK_START.md) as needed

### For Developers
1. Read [ARCHITECTURE.md](ARCHITECTURE.md) (20 min)
2. Review [API_REFERENCE.md](API_REFERENCE.md) (15 min)
3. Check [TESTING.md](TESTING.md) (10 min)

### For DevOps/Deployment
1. Read [DEPLOYMENT.md](DEPLOYMENT.md) (20 min)
2. Review [ARCHITECTURE.md](ARCHITECTURE.md) (20 min)
3. Check [TESTING.md](TESTING.md) (10 min)

## Documentation by Task

### I want to...

#### ...use the application
→ [QUICK_START.md](QUICK_START.md)
→ [USER_GUIDE.md](USER_GUIDE.md)

#### ...understand the system
→ [ARCHITECTURE.md](ARCHITECTURE.md)
→ [API_REFERENCE.md](API_REFERENCE.md)

#### ...run tests
→ [TESTING.md](TESTING.md)

#### ...deploy the application
→ [DEPLOYMENT.md](DEPLOYMENT.md)

#### ...troubleshoot issues
→ [USER_GUIDE.md](USER_GUIDE.md) (Troubleshooting section)
→ [DEPLOYMENT.md](DEPLOYMENT.md) (Troubleshooting section)

## File Structure

```
docs/
├── INDEX.md              # This file
├── QUICK_START.md        # 5-minute quick start
├── USER_GUIDE.md         # Complete user guide
├── ARCHITECTURE.md       # System design
├── API_REFERENCE.md      # API documentation
├── TESTING.md            # Testing guide
└── DEPLOYMENT.md         # Deployment guide
```

## Documentation Statistics

| Document | Purpose | Read Time |
|----------|---------|-----------|
| QUICK_START.md | Get started | 5 min |
| USER_GUIDE.md | Complete guide | 15 min |
| ARCHITECTURE.md | System design | 20 min |
| API_REFERENCE.md | API docs | 15 min |
| TESTING.md | Testing | 10 min |
| DEPLOYMENT.md | Deployment | 20 min |

**Total Reading Time:** ~85 minutes

## Key Concepts

### Endpoints
Configurations for external services that LibreChat can connect to.

### YAML Configuration
The `librechat.yaml` file stores all endpoint configurations.

### Forms
User interface components for adding/editing endpoints.

### Validation
Input validation ensures data integrity.

### Error Handling
Graceful error recovery with user-friendly messages.

## Common Tasks

### Add an Endpoint
1. Press `A` on main screen
2. Fill in form fields
3. Press `Enter` to save

### Edit an Endpoint
1. Select endpoint
2. Press `E`
3. Modify fields
4. Press `Enter` to save

### Delete an Endpoint
1. Select endpoint
2. Press `D`
3. Confirm deletion

### Test a Connection
1. Select endpoint
2. Press `T`
3. View results

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `A` | Add endpoint |
| `E` | Edit endpoint |
| `D` | Delete endpoint |
| `T` | Test connection |
| `↑/↓` | Navigate |
| `Tab` | Next field |
| `Enter` | Submit |
| `Esc` | Cancel |
| `Q` | Quit |

## Troubleshooting

### Application won't start
- Check Python version: `python --version`
- Reinstall dependencies: `pip install -r requirements.txt`
- See [DEPLOYMENT.md](DEPLOYMENT.md)

### Can't save changes
- Check file permissions
- See [USER_GUIDE.md](USER_GUIDE.md)

### Form navigation issues
- Use Tab to move between fields
- See [USER_GUIDE.md](USER_GUIDE.md)

## Getting Help

1. **Quick questions?** → [QUICK_START.md](QUICK_START.md)
2. **How do I...?** → [USER_GUIDE.md](USER_GUIDE.md)
3. **Technical details?** → [ARCHITECTURE.md](ARCHITECTURE.md)
4. **API information?** → [API_REFERENCE.md](API_REFERENCE.md)
5. **Testing?** → [TESTING.md](TESTING.md)
6. **Deployment?** → [DEPLOYMENT.md](DEPLOYMENT.md)

## Document Maintenance

All documentation is maintained in the `docs/` folder and focuses on the Python implementation only.

### Last Updated
2025-11-26

### Version
0.1.0 (Pre-release)

---

**Start with [QUICK_START.md](QUICK_START.md) and choose your path!**

