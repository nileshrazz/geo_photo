# Geo-Photo Organizer

**Automatically organize your photos and videos by geolocation!**

This is a desktop application that:
- Scans a folder for images (JPG, PNG, TIFF) and videos (MP4, MKV, MOV, etc.)
- Extracts GPS coordinates from EXIF metadata
- Reverse-geocodes coordinates to country and city names
- Organizes files into a folder structure: `Country/City/YYYY-MM-DD/`

## Features

✅ **GUI-based workflow** — User-friendly PyQt5 interface  
✅ **Batch processing** — Scan hundreds of files at once  
✅ **Dry-run mode** — Preview changes before applying  
✅ **Copy or Move** — Choose to copy or move files  
✅ **Progress tracking** — Real-time progress bar  
✅ **Logging** — Full logs visible in the app  
✅ **Cross-platform** — Windows, macOS, Linux (with Python installed)  
✅ **CLI support** — Command-line interface for automation  

## Installation

### Requirements
- Python 3.8+
- Pillow (image processing)
- geopy (reverse geocoding)
- PyQt5 (GUI framework)

### Option 1: From Source (with Python)

```bash
git clone <repo-url>
cd geo_photo_app
pip install -e .
geo-photo-gui  # Launch GUI
```

### Option 2: Windows Executable (no Python needed)

Download the latest `.exe` from [Releases](https://github.com/yourname/geo-photo/releases) and run it.

## Usage

### GUI Mode

```bash
geo-photo-gui
```

1. **Select folders:**
   - Choose a source folder with photos/videos
   - Choose a destination folder for organized media

2. **Configure options:**
   - Enable "Dry Run" to preview (recommended for first time)
   - Choose "Copy" or "Move"

3. **Scan:**
   - Click "Scan Folder" — the app will find media and extract geolocation data

4. **Preview:**
   - Review the table showing files, coordinates, countries, and cities

5. **Organize:**
   - Click "Organize Files" to start
   - Files will be moved/copied to the destination folder

### CLI Mode

#### Scan a folder
```bash
geo-photo scan --source /path/to/photos
```

Output:
```
Filename                                 Country              City                 GPS
---------                                -------              ---                  ---
photo1.jpg                              United States        New York             40.7128, -74.0060
photo2.jpg                              France               Paris                48.8566, 2.3522
```

#### Organize files
```bash
geo-photo organize --source /path/to/photos --dest /path/to/organized --dry-run
```

Options:
- `--copy` (default) or `--move`: Copy or move files
- `--dry-run`: Preview without making changes

## Folder Structure

After organization, your files will be arranged like:

```
organized/
├── United States/
│   ├── New York/
│   │   ├── 2024-05-18/
│   │   │   └── photo1.jpg
│   │   │   └── photo2.jpg
│   │   └── 2024-05-19/
│   │       └── photo3.jpg
│   └── Los Angeles/
│       └── 2024-05-18/
│           └── photo4.jpg
├── France/
│   └── Paris/
│       └── 2024-05-20/
│           └── eiffel.jpg
└── Unknown/
    └── No Geotag/
        └── photo_without_gps.jpg
```

## Supported Formats

### Images
- JPG / JPEG
- PNG
- TIFF / TIF
- GIF
- BMP
- WebP

### Videos
- MP4
- MOV
- MKV
- AVI
- FLV
- WMV
- WebM
- M4V
- 3GP

## How It Works

1. **Media Scanner** — Recursively finds all supported image/video files
2. **EXIF Extraction** — Reads GPS coordinates from image metadata (using Pillow + piexif)
3. **Reverse Geocoding** — Converts lat/lon to country/city using Nominatim (OpenStreetMap)
4. **Organization** — Copies or moves files to the destination folder structure

## Troubleshooting

### No coordinates found?
- Check that your photos have EXIF GPS data embedded
- Some cameras/phones store location data differently
- Videos often don't have EXIF; check if metadata is embedded in the file

### Slow reverse geocoding?
- The app caches results to avoid redundant API calls
- Nominatim has rate limits; the app introduces delays (1 sec between calls)

### Files not moving?
- Check file permissions (source and destination folders)
- Enable "Dry Run" first to see what would happen
- Check the Logs tab for error messages

## Development

```bash
# Clone repo
git clone <repo-url>
cd geo_photo_app

# Install with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black src/ tests/

# Build Windows executable
python scripts/build_all.py
```

## Repository structure

- `src/geo_photo/` — package source code (GUI, CLI, core logic, models, utils)
- `docs/` — user and developer documentation
- `tests/` — unit tests for core functionality
- `scripts/` — build automation and packaging helpers
- `resources/` — static assets and icon reference
- `README.md` — main project overview and usage guide
- `LICENSE` — open source terms

## Initial commit note

This repository was initialized with a first commit containing the full project structure, documentation updates, and source files for the Geo-Photo Organizer application.

## Building Windows .exe

```bash
python scripts/build_all.py
```

This creates a single-file Windows executable in the `dist/` folder (no Python installation required).

## License

MIT License — see LICENSE file

## Contributing

Pull requests welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a PR

## Credits

- **Pillow** — Image processing
- **geopy** — Reverse geocoding
- **PyQt5** — GUI framework
- **Click** — CLI framework
- **Nominatim** — Free reverse geocoding service
