#!/bin/bash
# Quick Reference: Common Commands

# ============================================================
# INSTALLATION
# ============================================================

# Install package (development mode)
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"

# Install only runtime dependencies
pip install -r requirements.txt

# Install development tools
pip install -r requirements-dev.txt

# ============================================================
# RUNNING THE APP
# ============================================================

# Launch GUI
python -m geo_photo.main

# Or use installed command
geo-photo-gui

# ============================================================
# CLI COMMANDS
# ============================================================

# Scan folder (preview)
geo-photo scan --source /path/to/photos

# Organize files (dry run - preview only)
geo-photo organize --source /path/to/photos --dest /path/to/output --dry-run --copy

# Actually organize (copy mode)
geo-photo organize --source /path/to/photos --dest /path/to/output --copy

# Actually organize (move mode)
geo-photo organize --source /path/to/photos --dest /path/to/output --move

# ============================================================
# TESTING
# ============================================================

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_media_scanner.py

# Run with coverage report
pytest --cov=src/geo_photo tests/

# Run only fast tests
pytest -m "not slow"

# ============================================================
# CODE FORMATTING
# ============================================================

# Format code with Black
black src/ tests/

# Sort imports with isort
isort src/ tests/

# Check style with flake8
flake8 src/ tests/

# Type checking with mypy
mypy src/

# All at once
black src/ tests/ && isort src/ tests/ && flake8 src/ tests/

# ============================================================
# BUILDING
# ============================================================

# Build distributions (sdist + wheel)
python -m build

# Build Windows executable (on Windows only)
python scripts/build_all.py

# Or manually with PyInstaller
pyinstaller --onefile --windowed --name geo-photo src/geo_photo/main.py

# ============================================================
# DEVELOPMENT
# ============================================================

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Deactivate virtual environment
deactivate

# Clean build artifacts
rm -rf build/ dist/ *.egg-info __pycache__ .pytest_cache .mypy_cache

# ============================================================
# DOCUMENTATION
# ============================================================

# View main README
cat README.md

# View usage guide
cat docs/USAGE.md

# View architecture
cat docs/ARCHITECTURE.md

# View installation guide
cat docs/INSTALL.md

# ============================================================
# USEFUL ALIASES (add to ~/.bashrc or ~/.zshrc)
# ============================================================

# alias gp-gui='python -m geo_photo.main'
# alias gp-test='pytest tests/'
# alias gp-format='black src/ tests/ && isort src/ tests/'
# alias gp-scan='geo-photo scan'
# alias gp-org='geo-photo organize'

# ============================================================
# TROUBLESHOOTING COMMANDS
# ============================================================

# Check Python version
python --version

# Check if PyQt5 is installed
python -c "import PyQt5; print('PyQt5 OK')"

# Check if geopy is installed
python -c "import geopy; print('geopy OK')"

# Check all dependencies
python -c "import PIL, piexif, geopy, PyQt5, click; print('All OK')"

# List installed packages
pip list

# Show package info
pip show geo-photo

# ============================================================
# GIT WORKFLOW
# ============================================================

# Clone repository
git clone https://github.com/yourname/geo-photo.git

# Create feature branch
git checkout -b feature/your-feature

# Commit changes
git commit -m "feat: add your feature"

# Push to remote
git push origin feature/your-feature

# Create pull request
# (via GitHub web interface)

# ============================================================
