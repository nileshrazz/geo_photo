"""File type validators."""

from pathlib import Path

# Supported image formats
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.tiff', '.tif', '.gif', '.bmp', '.webp'}

# Supported video formats
VIDEO_EXTENSIONS = {'.mp4', '.mov', '.mkv', '.avi', '.flv', '.wmv', '.webm', '.m4v', '.3gp'}

# All supported formats
ALL_EXTENSIONS = IMAGE_EXTENSIONS | VIDEO_EXTENSIONS


def is_image(file_path: Path) -> bool:
    """Check if file is a supported image format."""
    return file_path.suffix.lower() in IMAGE_EXTENSIONS


def is_video(file_path: Path) -> bool:
    """Check if file is a supported video format."""
    return file_path.suffix.lower() in VIDEO_EXTENSIONS


def is_supported_media(file_path: Path) -> bool:
    """Check if file is a supported media type."""
    return file_path.suffix.lower() in ALL_EXTENSIONS


def get_media_type(file_path: Path) -> str:
    """Get media type: 'image', 'video', or 'unknown'."""
    if is_image(file_path):
        return "image"
    if is_video(file_path):
        return "video"
    return "unknown"
