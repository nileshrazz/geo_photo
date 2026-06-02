"""Reverse geocoding: convert coordinates to location names."""

import logging
from typing import Optional, Tuple, Dict
from geopy.geocoders import Nominatim
from geopy.exc import GeocoderServiceError, GeocoderTimedOut, GeocoderUnavailable
import time

logger = logging.getLogger(__name__)


class Geocoder:
    """Converts GPS coordinates to location names (country, city)."""
    
    def __init__(self, cache: Optional[Dict] = None, delay: float = 1.0, timeout: float = 10.0):
        """
        Initialize geocoder.
        
        Args:
            cache: Optional dict to cache results
            delay: Delay (seconds) between API calls
            timeout: Request timeout in seconds for reverse geocoding
        """
        self.geocoder = Nominatim(user_agent="geo_photo_organizer", timeout=timeout)
        self.cache = cache or {}
        self.delay = delay
        self.timeout = timeout
        self.last_call = 0
    
    def reverse_geocode(
        self,
        latitude: float,
        longitude: float
    ) -> Tuple[Optional[str], Optional[str]]:
        """
        Reverse geocode coordinates to country and city.
        
        Returns: (country, city) tuple
        """
        # Check cache first
        cache_key = f"{latitude:.4f},{longitude:.4f}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        # Rate limiting
        time.sleep(max(0, self.delay - (time.time() - self.last_call)))
        
        try:
            self.last_call = time.time()
            location = self.geocoder.reverse(
                f"{latitude}, {longitude}",
                exactly_one=True,
                timeout=self.timeout,
            )
            if location is None:
                logger.warning(
                    f"Reverse geocode returned no result for {latitude}, {longitude}"
                )
                self.cache[cache_key] = (None, None)
                return None, None

            address = location.raw.get("address", {})
            country = address.get("country")
            city = address.get("city") or address.get("town") or address.get("village")
            result = (country, city)
            self.cache[cache_key] = result
            logger.info(
                f"Reverse geocoded {latitude:.4f}, {longitude:.4f} "
                f"to {country}, {city}"
            )
            return result
        except (GeocoderTimedOut, GeocoderServiceError, GeocoderUnavailable) as e:
            logger.warning(
                f"Reverse geocoding error for {latitude}, {longitude}: {e}"
            )
            self.cache[cache_key] = (None, None)
            return None, None
        except Exception as e:
            logger.warning(
                f"Error reverse geocoding {latitude}, {longitude}: {e}"
            )
            self.cache[cache_key] = (None, None)
            return None, None
