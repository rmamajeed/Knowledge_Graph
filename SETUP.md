# Quick Setup Guide (using `uv`)

This project uses `uv` for ultra-fast dependency management.

## 1. Install `uv` (One-time setup)
If you don't have `uv` installed:
```bash
# macOS/Linux
curl -lsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 2. Setup Project
Run these commands in the project folder:

```bash
# 1. Create virtual environment and install dependencies (All-in-one command)
uv sync

# 2. Activate the virtual environment
# Linux/macOS:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate
```

## 3. Verify & Run
```bash
# Check if installed correctly
uv pip list

# Run the Agent
adk web
```

## Useful Commands
- **Add a package:** `uv add package_name`
- **Remove a package:** `uv remove package_name`
- **Update all packages:** `uv lock --upgrade`
