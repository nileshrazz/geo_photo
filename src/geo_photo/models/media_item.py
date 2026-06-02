"""Media item dataclass."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional
from datetime import datetime


@dataclass
class MediaItem:
    """Represents an image or video file with metadata."""
    
    path: Path
    filename: str
    file_type: str  # 'image' or 'video'
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    country: Optional[str] = None
    city: Optional[str] = None
    date_taken: Optional[datetime] = None
    width: Optional[int] = None
    height: Optional[int] = None
    camera_make: Optional[str] = None
    camera_model: Optional[str] = None
    f_stop: Optional[str] = None
    exposure_time: Optional[str] = None
    iso_speed: Optional[str] = None
    file_size: int = 0
    error: Optional[str] = None
    
    def has_geotag(self) -> bool:
        """Check if media has valid geolocation data."""
        return self.latitude is not None and self.longitude is not None
    
    def has_location_name(self) -> bool:
        """Check if media has reverse-geocoded location name."""
        return self.country is not None and self.city is not None
    
    def get_folder_path(self) -> str:
        """Generate destination folder path: Country/City/YYYY-MM-DD or Location/lat_lon/YYYY-MM-DD."""
        date_str = self.date_taken.strftime("%Y-%m-%d") if self.date_taken else "Unknown Date"

        if self.has_location_name():
            return f"{self.country}/{self.city}/{date_str}"

        if self.has_geotag():
            return f"Location/{self.latitude:.4f}_{self.longitude:.4f}/{date_str}"

        return "Unknown/No Geotag"
    
    def __str__(self) -> str:
        return f"{self.filename} ({self.country}, {self.city})" if self.city else self.filename
