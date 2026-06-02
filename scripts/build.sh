#!/bin/bash
# Build script for Linux/Mac
# Run from project root

python scripts/build_all.py

if [ $? -eq 0 ]; then
    echo ""
    echo "Build successful!"
    echo "Executable is in dist/"
else
    echo "Build failed!"
    exit 1
fi
