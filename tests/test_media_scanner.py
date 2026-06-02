"""Test suite for media scanner."""

import pytest
from pathlib import Path
from geo_photo.core import MediaScanner
from geo_photo.utils import is_supported_media


def test_media_scanner_finds_images(tmp_path):
    """Test that scanner finds image files."""
    # Create test images
    (tmp_path / "image1.jpg").touch()
    (tmp_path / "image2.png").touch()
    
    scanner = MediaScanner(tmp_path)
    items = scanner.scan()
    
    assert len(items) == 2
    assert items[0].filename in ["image1.jpg", "image2.png"]


def test_media_scanner_finds_videos(tmp_path):
    """Test that scanner finds video files."""
    (tmp_path / "video1.mp4").touch()
    (tmp_path / "video2.mkv").touch()
    
    scanner = MediaScanner(tmp_path)
    items = scanner.scan()
    
    assert len(items) == 2
    assert all(item.file_type == "video" for item in items)


def test_media_scanner_ignores_unsupported(tmp_path):
    """Test that scanner ignores unsupported file types."""
    (tmp_path / "image.jpg").touch()
    (tmp_path / "document.pdf").touch()
    (tmp_path / "text.txt").touch()
    
    scanner = MediaScanner(tmp_path)
    items = scanner.scan()
    
    assert len(items) == 1
    assert items[0].filename == "image.jpg"
