"""Module to test EXIF extraction."""

from pathlib import Path
from geo_photo.core import ExifExtractor


def test_extract_gps_no_exif(tmp_path):
    """Test extraction from image without EXIF."""
    # Create dummy image file
    test_file = tmp_path / "no_exif.jpg"
    test_file.write_bytes(b"fake jpeg")
    
    extractor = ExifExtractor()
    lat, lon = extractor.extract_gps(test_file)
    
    assert lat is None
    assert lon is None


def test_extract_date_no_exif(tmp_path):
    """Test date extraction from image without EXIF."""
    test_file = tmp_path / "no_date.jpg"
    test_file.write_bytes(b"fake jpeg")
    
    extractor = ExifExtractor()
    date = extractor.extract_date(test_file)
    
    assert date is None
