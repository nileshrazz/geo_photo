"""Main entry point for GUI application."""

import sys
import logging
from PyQt5.QtWidgets import QApplication
from geo_photo.ui import MainWindow
from geo_photo.utils import setup_logger

# Setup logging
logger = setup_logger(
    "geo_photo",
    level=logging.INFO
)


def main():
    """Start the application."""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
