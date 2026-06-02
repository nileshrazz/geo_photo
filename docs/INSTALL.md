# Installation Guide

## Installation Methods

### Method 1: Windows Executable (Recommended for non-developers)

1. Download `geo-photo.exe` from [Releases](https://github.com/yourname/geo-photo/releases)
2. Run the .exe file
3. Done! No installation needed, no Python required.

### Method 2: Python Package (for developers or automation)

#### Prerequisites
- Python 3.8 or higher
- pip package manager

#### Install from Source

```bash
# Clone repository
git clone https://github.com/yourname/geo-photo.git
cd geo_photo_app

# Install package
pip install -e .

# Launch GUI
geo-photo-gui

# Or use CLI
geo-photo scan --source /path/to/photos
geo-photo organize --source /path/to/photos --dest /path/to/output
```

#### Install from PyPI (when published)

```bash
pip install geo-photo
geo-photo-gui
```

### Method 3: Development Setup

For contributors:

```bash
# Clone repo
git clone https://github.com/yourname/geo-photo.git
cd geo_photo_app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run app
python -m geo_photo.main
```

## Troubleshooting

### "Python is not installed"
- Download Python 3.8+ from [python.org](https://www.python.org/downloads/)
- Check "Add Python to PATH" during installation
- Verify: `python --version`

### "ModuleNotFoundError: No module named 'PyQt5'"
- Install dependencies: `pip install -r requirements.txt`

### "Permission denied" on Linux/Mac
- Make script executable: `chmod +x scripts/build.sh`

### GUI doesn't appear
- Check that PyQt5 is installed: `python -c "import PyQt5; print('OK')"`
- Try CLI mode: `geo-photo scan --source /path`

## System Requirements

| Component | Windows | macOS | Linux |
|-----------|---------|-------|-------|
| Python | 3.8+ | 3.8+ | 3.8+ |
| RAM | 512 MB | 512 MB | 512 MB |
| Disk | 200 MB | 200 MB | 200 MB |
| GUI | PyQt5 | PyQt5 | PyQt5 |

## Performance Tips

- For large photo libraries (1000+ files): Use `--dry-run` first
- Close other applications to free up RAM
- Use an SSD for faster file operations
- The reverse geocoding API has rate limits; plan ~1 second per unique location
