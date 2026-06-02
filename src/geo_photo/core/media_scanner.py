"""Media scanner for finding images and videos in folders."""

import logging
from pathlib import Path
from typing import List, Optional
from geo_photo.models import MediaItem
from geo_photo.utils import is_supported_media, get_media_type

logger = logging.getLogger(__name__)


class MediaScanner:
    """Scans a folder for media files (images and videos)."""
    
    def __init__(self, source_folder: Path):
        """Initialize scanner with source folder."""
        self.source_folder = Path(source_folder)
        if not self.source_folder.is_dir():
            raise ValueError(f"Source folder not found: {self.source_folder}")
    
    def scan(
        self,
        recursive: bool = True,
        extensions: Optional[set] = None,
    ) -> List[MediaItem]:
        """Scan folder and return list of MediaItem objects."""
        media_items = []
        
        pattern = "**/*" if recursive else "*"
        
        for file_path in self.source_folder.glob(pattern):
            if file_path.is_file() and self._matches_extensions(file_path, extensions):
                try:
                    media_type = get_media_type(file_path)
                    item = MediaItem(
                        path=file_path,
                        filename=file_path.name,
                        file_type=media_type,
                        file_size=file_path.stat().st_size,
                    )
                    media_items.append(item)
                    logger.info(f"Found: {file_path}")
                except Exception as e:
                    logger.warning(
                        f"Error processing {file_path}: {str(e)}"
                    )
        
        logger.info(f"Scanned {len(media_items)} media files")
        return media_items

    def _matches_extensions(
        self,
        file_path: Path,
        extensions: Optional[set] = None,
    ) -> bool:
        if not extensions:
            return is_supported_media(file_path)
        return file_path.suffix.lower() in extensions
