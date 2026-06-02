"""Build script for creating Windows .exe and distributions."""

import os
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent.parent
root = here.parent


def build_distributions():
    """Build sdist and wheel."""
    print("Building source distribution and wheel...")
    subprocess.check_call(
        [sys.executable, "-m", "pip", "install", "-U", "build"]
    )
    subprocess.check_call(
        [sys.executable, "-m", "build", str(root)]
    )
    print("✓ Distributions created in dist/")


def build_windows_exe():
    """Build Windows executable with PyInstaller."""
    if not sys.platform.startswith("win"):
        print("⚠ Windows platform not detected; skipping .exe build")
        return
    
    print("Building Windows executable...")
    try:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "pyinstaller"]
        )
        
        # Path to main GUI script
        main_script = root / "src" / "geo_photo" / "main.py"
        
        subprocess.check_call([
            sys.executable, "-m", "PyInstaller",
            "--onefile",
            "--windowed",
            "--name", "geo-photo",
            "--icon", "resources/icon.ico",  # optional
            str(main_script)
        ])
        
        print("✓ Windows .exe created in dist/")
    
    except subprocess.CalledProcessError as e:
        print(f"⚠ PyInstaller build failed: {e}")


if __name__ == "__main__":
    print("🔨 Building geo-photo...\n")
    build_distributions()
    build_windows_exe()
    print("\n✅ Build complete!")
