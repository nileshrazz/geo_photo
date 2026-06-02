# Contributing

We welcome contributions! Here's how to get involved.

## Setting Up Development Environment

```bash
# Clone repo
git clone https://github.com/yourname/geo-photo.git
cd geo_photo_app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_media_scanner.py

# Run with coverage
pytest --cov=src/geo_photo tests/

# Run only fast tests
pytest -m "not slow"
```

## Code Style

We use **Black** for formatting and **isort** for imports.

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Check with flake8
flake8 src/ tests/

# Type checking
mypy src/
```

## Submitting Changes

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/your-feature`
3. **Make changes** and write tests
4. **Format code**: `black` + `isort`
5. **Run tests**: `pytest` (all must pass)
6. **Commit**: `git commit -m "Add feature: ..."`
7. **Push**: `git push origin feature/your-feature`
8. **Pull Request**: Submit PR with description

## Commit Message Guidelines

```
<type>: <subject>

<body>

Closes #<issue-number>
```

Types: feat, fix, docs, style, refactor, test, chore

Example:
```
feat: add video EXIF extraction

Implement ffmpeg-based metadata extraction for MP4 and MKV files.
Handles missing metadata gracefully.

Closes #42
```

## Code Review Checklist

Before submitting, ensure:
- [ ] Code follows PEP 8 (use Black)
- [ ] All tests pass (`pytest`)
- [ ] New features have tests
- [ ] No unused imports or variables
- [ ] Type hints where applicable
- [ ] Docstrings for public functions/classes
- [ ] README or docs updated

## Project Structure

```
geo_photo_app/
├── src/geo_photo/        ← Main code (edit here)
├── tests/                ← Unit tests (add tests here)
├── docs/                 ← Documentation
├── scripts/              ← Build scripts
└── resources/            ← Static files
```

## Common Tasks

### Add a new feature

1. Create feature branch
2. Add code to `src/geo_photo/`
3. Add tests to `tests/`
4. Update docs if needed
5. Submit PR

### Fix a bug

1. Create bug fix branch
2. Add regression test that fails with current code
3. Fix the bug
4. Verify test passes
5. Submit PR

### Update documentation

1. Edit files in `docs/`
2. Or update docstrings in code
3. Verify formatting (Markdown)
4. Submit PR

## Areas Needing Contribution

- [ ] Video EXIF/metadata extraction
- [ ] GUI improvements (dark mode, themes)
- [ ] Performance optimization
- [ ] Additional reverse geocoding backends
- [ ] Translation (i18n) support
- [ ] macOS/Linux testing
- [ ] Documentation improvements

## Questions?

- Check existing issues/PRs
- Open an issue to discuss
- Tag maintainers for guidance

Thanks for contributing! 🙏
