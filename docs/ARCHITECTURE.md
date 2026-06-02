# Architecture Overview

## Project Structure

```
geo_photo_app/
├── src/geo_photo/                    # Main package
│   ├── __init__.py                   # Package initialization
│   ├── main.py                       # GUI entry point
│   ├── cli.py                        # CLI entry point
│   ├── core/                         # Core business logic
│   │   ├── media_scanner.py          # Find media files
│   │   ├── exif_extractor.py         # Extract GPS from EXIF
│   │   ├── geocoder.py               # Reverse geocoding (coords → location)
│   │   └── organizer.py              # Organize files into folders
│   ├── models/
│   │   └── media_item.py             # MediaItem dataclass
│   ├── ui/                           # GUI components
│   │   ├── main_window.py            # Main PyQt5 window
│   │   └── worker.py                 # Worker thread for long operations
│   └── utils/
│       ├── logger.py                 # Logging utilities
│       └── validators.py             # File type validators
├── tests/                            # Unit and integration tests
│   └── test_media_scanner.py
├── scripts/                          # Build and utility scripts
│   ├── build_all.py                  # Universal builder
│   ├── build.bat                     # Windows batch build
│   ├── build.sh                      # Linux/Mac build
│   └── geo-photo.spec                # PyInstaller config
├── docs/
│   └── INSTALL.md                    # Installation guide
├── resources/                        # Static resources (icons, etc.)
├── pyproject.toml                    # Python packaging metadata
├── requirements.txt                  # Runtime dependencies
├── requirements-dev.txt              # Development dependencies
├── README.md                         # Main documentation
├── LICENSE                           # MIT License
└── .gitignore                        # Git ignore rules
```

## Data Flow

```
┌─────────────────────────────────────────────────┐
│             User Interface (PyQt5)              │
│  ┌──────────────────────────────────────────┐   │
│  │ • Folder selection                       │   │
│  │ • Dry-run / Copy-or-Move options         │   │
│  │ • Preview table                          │   │
│  │ • Progress bar & logs                    │   │
│  └──────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │   MediaScanner                    │
        │  (Find supported files)           │
        │  → List[Path]                     │
        └───────────────────────────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │   ExifExtractor                   │
        │  (Read GPS coordinates)           │
        │  → (lat, lon, date)               │
        └───────────────────────────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │   Geocoder                        │
        │  (Convert coords to location)     │
        │  → (country, city)                │
        └───────────────────────────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │   MediaItem (enriched)            │
        │  • All metadata collected         │
        │  • Destination folder calculated  │
        └───────────────────────────────────┘
                        │
                        ▼
        ┌───────────────────────────────────┐
        │   Organizer                       │
        │  (Copy/move files)                │
        │  → Destination folder structure   │
        └───────────────────────────────────┘
```

## Key Components

### 1. MediaItem (models/media_item.py)
- Dataclass representing a single image/video
- Stores: path, filename, EXIF GPS, geocoded location, date, file size
- Methods: `has_geotag()`, `has_location_name()`, `get_folder_path()`

### 2. MediaScanner (core/media_scanner.py)
- Recursively finds supported media files in a folder
- Returns list of MediaItem objects (without EXIF data initially)
- Supports: JPG, PNG, TIFF, MP4, MKV, MOV, etc.

### 3. ExifExtractor (core/exif_extractor.py)
- Uses Pillow + piexif to read EXIF metadata from images
- Extracts GPS coordinates in DMS format, converts to decimal
- Extracts DateTime taken
- Handles missing/malformed EXIF gracefully

### 4. Geocoder (core/geocoder.py)
- Uses geopy + Nominatim (OpenStreetMap) for reverse geocoding
- Converts (lat, lon) → (country, city)
- Caches results to avoid redundant API calls
- Rate-limited to ~1 second per call

### 5. Organizer (core/organizer.py)
- Copies or moves files to destination folder structure
- Destination: `{dest}/{country}/{city}/{YYYY-MM-DD}/`
- Handles filename conflicts by appending counter
- Dry-run mode to preview changes
- Progress callback for UI updates

### 6. MainWindow (ui/main_window.py)
- PyQt5 main application window
- Workflow:
  1. User selects source and destination folders
  2. Click "Scan" → MediaScanner runs in worker thread
  3. Table updates with preview of files + geolocation
  4. Click "Organize" → Organizer runs in worker thread
  5. Progress bar updates; logs shown in real-time

### 7. WorkerThread (ui/worker.py)
- QThread subclass to run long operations without blocking UI
- Emits progress and completion signals
- Used for scanning and organizing operations

## Design Patterns

### 1. Worker Thread Pattern
- Long-running tasks (scan, organize) run in separate QThread
- Prevents UI freezing
- Uses Qt signals for communication between threads

### 2. Dataclass Pattern
- MediaItem is a dataclass for clean, immutable data representation
- Easy to serialize, test, and debug

### 3. Configuration Object
- Options (copy vs move, dry-run) passed through method parameters
- CLI and GUI both use same core logic

### 4. Progress Callback
- Organizer accepts optional progress callback
- GUI passes lambda to update progress bar
- CLI uses click progressbar

## External Dependencies

| Package | Purpose | License |
|---------|---------|---------|
| Pillow | Image processing, EXIF reading | PIL |
| piexif | EXIF parsing (alternative to Pillow's EXIF) | MIT |
| geopy | Reverse geocoding (Nominatim backend) | Geospatial Data Abstraction Library |
| PyQt5 | GUI framework | PyQt5 License |
| Click | CLI framework | BSD |

## Error Handling

- **Missing EXIF:** Files without GPS are logged and skipped or assigned "Unknown" location
- **API Failures:** Geopy errors are caught; reverse geocoding returns None
- **File Conflicts:** Organizer renames duplicates with counters
- **Permission Errors:** Handled and logged; operation continues
- **Invalid Paths:** User is prompted to select valid folders

## Future Enhancements

- [ ] Video geolocation extraction (via ffmpeg metadata)
- [ ] GUI progress for individual file operations
- [ ] Batch rename templates
- [ ] IPTC keyword tagging
- [ ] Web interface
- [ ] Dark mode
- [ ] Custom folder naming schemes
- [ ] Integration with cloud storage (S3, Google Photos, etc.)
