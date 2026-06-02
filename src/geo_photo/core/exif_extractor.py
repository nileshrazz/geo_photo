"""EXIF and GPS data extractor."""

import logging
from pathlib import Path
from typing import Tuple, Optional
from datetime import datetime
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS

logger = logging.getLogger(__name__)


class ExifExtractor:
    """Extracts EXIF and GPS data from media files."""
    
    @staticmethod
    def extract_gps(file_path: Path) -> Tuple[Optional[float], Optional[float]]:
        """Extract GPS coordinates from image file."""
        try:
            image = Image.open(file_path)
            exif_data = image._getexif()
            
            if not exif_data:
                logger.debug(f"No EXIF data found in {file_path}")
                return None, None
            
            gps_ifd = None
            for tag, value in exif_data.items():
                if TAGS.get(tag) == "GPSInfo":
                    gps_ifd = value
                    break
            
            if not gps_ifd:
                logger.debug(f"No GPS data found in {file_path}")
                return None, None
            
            # Parse GPS data
            gps_data = {}
            for tag, value in gps_ifd.items():
                gps_tag = GPSTAGS.get(tag, tag)
                gps_data[gps_tag] = value
            
            # Extract latitude and longitude
            lat = ExifExtractor._dms_to_decimal(
                gps_data.get("GPSLatitude"),
                gps_data.get("GPSLatitudeRef"),
            )
            lon = ExifExtractor._dms_to_decimal(
                gps_data.get("GPSLongitude"),
                gps_data.get("GPSLongitudeRef"),
            )
            
            if lat is not None and lon is not None:
                logger.info(f"Extracted GPS: {lat}, {lon} from {file_path}")
            
            return lat, lon
        
        except Exception as e:
            logger.warning(f"Error extracting GPS from {file_path}: {e}")
            return None, None
    
    @staticmethod
    def extract_date(file_path: Path) -> Optional[datetime]:
        """Extract date taken from image EXIF."""
        try:
            image = Image.open(file_path)
            exif_data = image._getexif()

            if not exif_data:
                return None

            for tag, value in exif_data.items():
                tag_name = TAGS.get(tag)
                if tag_name in ("DateTimeOriginal", "DateTime"): 
                    try:
                        return datetime.strptime(value, "%Y:%m:%d %H:%M:%S")
                    except Exception as e:
                        logger.warning(
                            f"Error parsing date from {file_path}: {e}"
                        )
                        return None

            return None

        except Exception as e:
            logger.warning(f"Error extracting date from {file_path}: {e}")
            return None

    @staticmethod
    def extract_image_info(file_path: Path) -> dict:
        """Extract additional EXIF image metadata."""
        try:
            with Image.open(file_path) as image:
                info = {
                    "width": image.width,
                    "height": image.height,
                    "camera_make": None,
                    "camera_model": None,
                    "f_stop": None,
                    "exposure_time": None,
                    "iso_speed": None,
                }
                exif_data = image._getexif()
                if not exif_data:
                    return info

                for tag, value in exif_data.items():
                    tag_name = TAGS.get(tag)
                    if not tag_name:
                        continue
                    if tag_name == "Make":
                        info["camera_make"] = str(value)
                    elif tag_name == "Model":
                        info["camera_model"] = str(value)
                    elif tag_name == "FNumber":
                        if isinstance(value, tuple) and len(value) == 2 and value[1]:
                            info["f_stop"] = f"f/{value[0] / value[1]:.1f}"
                    elif tag_name == "ExposureTime":
                        if isinstance(value, tuple) and len(value) == 2 and value[1]:
                            info["exposure_time"] = f"{value[0]}/{value[1]} sec"
                        else:
                            info["exposure_time"] = str(value)
                    elif tag_name == "ISOSpeedRatings":
                        info["iso_speed"] = str(value)

                return info
        except Exception as e:
            logger.warning(f"Error extracting image info from {file_path}: {e}")
            return {
                "width": None,
                "height": None,
                "camera_make": None,
                "camera_model": None,
                "f_stop": None,
                "exposure_time": None,
                "iso_speed": None,
            }
    
    @staticmethod
    def _dms_to_decimal(
        dms_tuple: Optional[Tuple],
        ref: Optional[str]
    ) -> Optional[float]:
        """Convert DMS (Degrees, Minutes, Seconds) to decimal format."""
        if not dms_tuple or not ref:
            return None

        def _to_float(value):
            if value is None:
                return None
            if isinstance(value, tuple) and len(value) == 2:
                numerator, denominator = value
                return float(numerator) / float(denominator) if denominator else None
            return float(value)

        try:
            degrees = _to_float(dms_tuple[0])
            minutes = _to_float(dms_tuple[1])
            seconds = _to_float(dms_tuple[2])
            if degrees is None or minutes is None or seconds is None:
                return None

            decimal = degrees + (minutes / 60.0) + (seconds / 3600.0)

            # Apply reference direction
            if ref in ('S', 'W'):
                decimal = -decimal

            return decimal

        except (TypeError, IndexError, ZeroDivisionError) as e:
            logger.warning(f"Error converting DMS: {e}")
            return None
