"""File organizer: move/copy media files to destination folders."""

import logging
import shutil
from pathlib import Path
from typing import List, Optional, Callable
from geo_photo.models import MediaItem

logger = logging.getLogger(__name__)


class Organizer:
    """Organizes media files into folder structure by location."""
    
    def __init__(self, dest_folder: Path):
        """Initialize organizer with destination folder."""
        self.dest_folder = Path(dest_folder)
        self.dest_folder.mkdir(parents=True, exist_ok=True)
    
    def organize(
        self,
        media_items: List[MediaItem],
        copy: bool = True,
        dry_run: bool = False,
        progress_callback: Optional[Callable[[int, int], None]] = None,
    ) -> dict:
        """
        Organize media items into destination folder structure.
        
        Args:
            media_items: List of MediaItem objects
            copy: If True, copy files; if False, move
            dry_run: If True, don't actually move/copy files
            progress_callback: Callback function(current, total)
        
        Returns: Dict with success/failure statistics
        """
        stats = {
            "total": len(media_items),
            "success": 0,
            "failed": 0,
            "skipped": 0,
            "errors": [],
        }
        
        for idx, item in enumerate(media_items):
            if progress_callback:
                progress_callback(idx + 1, len(media_items))
            
            try:
                if not item.has_geotag():
                    logger.warning(
                        f"No GPS metadata for {item.filename}; placing in Unknown/No Geotag"
                    )
                    dest_dir = self.dest_folder / "Unknown" / "No Geotag"
                    dest_dir.mkdir(parents=True, exist_ok=True)
                    dest_path = dest_dir / item.filename
                    if dest_path.exists():
                        dest_path = self._resolve_conflict(dest_path)
                else:
                    dest_path = self._get_destination_path(item)

                if dry_run:
                    logger.info(
                        f"[DRY RUN] Would copy/move: {item.path} -> {dest_path}"
                    )
                    stats["success"] += 1
                else:
                    self._copy_or_move_file(item.path, dest_path, copy=copy)
                    logger.info(f"Organized: {item.filename} -> {dest_path}")
                    stats["success"] += 1
            
            except Exception as e:
                error_msg = f"Error organizing {item.filename}: {str(e)}"
                logger.error(error_msg)
                stats["failed"] += 1
                stats["errors"].append(error_msg)
        
        return stats
    
    def _get_destination_path(self, item: MediaItem) -> Path:
        """Get the destination file path for a media item."""
        folder_path = item.get_folder_path()
        dest_dir = self.dest_folder / folder_path
        dest_dir.mkdir(parents=True, exist_ok=True)
        
        # Handle filename conflicts
        dest_file = dest_dir / item.filename
        if dest_file.exists():
            dest_file = self._resolve_conflict(dest_file)
        
        return dest_file
    
    def _resolve_conflict(self, file_path: Path) -> Path:
        """Resolve filename conflict by adding a number."""
        stem = file_path.stem
        suffix = file_path.suffix
        counter = 1
        
        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = file_path.parent / new_name
            if not new_path.exists():
                logger.info(f"Renamed: {file_path.name} -> {new_name}")
                return new_path
            counter += 1
    
    def _copy_or_move_file(
        self,
        src: Path,
        dst: Path,
        copy: bool = True
    ) -> None:
        """Copy or move a file, preserving metadata."""
        if copy:
            shutil.copy2(src, dst)
        else:
            shutil.move(src, dst)
