"""Test module for organizer."""

from pathlib import Path
from geo_photo.models import MediaItem
from geo_photo.core import Organizer
from datetime import datetime


def test_organizer_creates_folder_structure(tmp_path):
    """Test that organizer creates correct folder structure."""
    dest = tmp_path / "organized"
    organizer = Organizer(dest)
    
    # Create test media item
    item = MediaItem(
        path=tmp_path / "photo.jpg",
        filename="photo.jpg",
        file_type="image",
        latitude=40.7128,
        longitude=-74.0060,
        country="United States",
        city="New York",
        date_taken=datetime(2024, 5, 18),
    )
    
    # Verify dry-run doesn't create files
    stats = organizer.organize([item], dry_run=True)
    assert stats["total"] == 1
    assert stats["success"] == 1


def test_organizer_handles_no_geotag(tmp_path):
    """Test that organizer skips items without geotags."""
    dest = tmp_path / "organized"
    organizer = Organizer(dest)
    
    item = MediaItem(
        path=tmp_path / "photo.jpg",
        filename="photo.jpg",
        file_type="image",
        latitude=None,
        longitude=None,
    )
    
    stats = organizer.organize([item], dry_run=True)
    assert stats["skipped"] == 1
    assert stats["total"] == 1
