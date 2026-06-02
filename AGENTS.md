# Agent Instructions - geo-photo

Welcome to the `geo-photo` project. This file is the primary AI agent guidance for code work in this repository. Prefer linked documentation over copying implementation details.

## 🚀 Quick Start
- **Install**: `python -m pip install -e ".[dev]"`
- **Run GUI**: `geo-photo-gui` or `python src/geo_photo/main.py`
- **Run CLI**: `geo-photo` or `python src/geo_photo/cli.py`
- **Test**: `pytest`
- **Format**: `black src/ tests/` and `isort src/ tests/`

## 🏗️ Architecture & Structure
Refer to [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the detailed technical overview.

- `src/geo_photo/core/`: Core business logic for scanning, EXIF extraction, reverse geocoding, and organizing media.
- `src/geo_photo/ui/`: PyQt5 UI components and worker thread support.
- `src/geo_photo/models/`: Domain models, primarily `MediaItem`.
- `src/geo_photo/utils/`: Shared utilities such as logging and validation.
- `scripts/`: Build and packaging helpers.

## 🛠️ Key Conventions
- **Formatting**: Use `black` with 79-character line length and `isort` for imports.
- **Python version**: Target Python 3.8+ as defined in `pyproject.toml`.
- **Entry points**: CLI and GUI entry points are defined in `pyproject.toml` under `[project.scripts]`.
- **UI Concurrency**: Long-running GUI tasks must use `src/geo_photo/ui/worker.py` to avoid blocking the Qt event loop.
- **Core reuse**: CLI and GUI share the same core logic in `src/geo_photo/core/`.
- **Data model**: Prefer the `MediaItem` dataclass from `src/geo_photo/models/media_item.py` for media metadata.
- **Geocoding**: Reverse geocoding is implemented in `src/geo_photo/core/geocoder.py` using `geopy` with Nominatim.
- **Error handling**: Gracefully handle missing EXIF data, API failures, file permission issues, and duplicate filename conflicts.

## 🧪 Testing
- Use `pytest` in the `tests/` directory.
- Add tests for new features and bug fixes.
- Keep tests focused on core logic rather than GUI rendering.

## 📦 Packaging & Build
- Use `pyproject.toml` for package metadata, dependencies, and scripts.
- Build scripts are in `scripts/`; Windows packaging uses `scripts/build.bat` or `scripts/build_all.py`.

## 📚 Useful References
- `README.md` — user-facing overview and usage examples
- `docs/ARCHITECTURE.md` — architecture and design summary
- `pyproject.toml` — dependency and entry-point configuration
- `CONTRIBUTING.md` — contribution conventions
