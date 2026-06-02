"""Test module for geocoder."""

from geo_photo.core import Geocoder


def test_geocoder_caches_results():
    """Test that geocoder caches results."""
    cache = {}
    geocoder = Geocoder(cache=cache)
    
    # First call (would call API)
    country1, city1 = geocoder.reverse_geocode(40.7128, -74.0060)
    
    # Verify result is cached
    assert (40.7128, -74.0060) in cache or len(cache) > 0


def test_geocoder_handles_invalid_coords():
    """Test geocoder with invalid coordinates."""
    geocoder = Geocoder()
    
    # Very large invalid coordinates
    country, city = geocoder.reverse_geocode(999.0, 999.0)
    
    # Should return None gracefully
    assert country is None or country == "" or city is None
