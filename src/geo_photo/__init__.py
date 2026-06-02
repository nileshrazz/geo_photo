"""Geo-Photo: Organize media by geolocation."""

__version__ = "0.1.0"
__author__ = "Nilesh Kumar"
__license__ = "MIT"

import logging

# Configure root logger
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)
