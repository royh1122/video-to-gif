#!/bin/bash
# 
# Quick setup script for video2gif converter
# This script checks dependencies and sets up the environment

echo "Video2GIF Converter Setup"
echo "========================"

# Check if FFmpeg is installed
if command -v ffmpeg &> /dev/null; then
    echo "✓ FFmpeg found: $(which ffmpeg)"
    ffmpeg -version | head -1
else
    echo "✗ FFmpeg not found!"
    echo ""
    echo "Please install FFmpeg:"
    echo "  Ubuntu/Debian: sudo apt install ffmpeg"
    echo "  macOS: brew install ffmpeg"
    echo "  Or visit: https://ffmpeg.org/download.html"
    exit 1
fi

# Check if Python 3 is installed
if command -v python3 &> /dev/null; then
    echo "✓ Python3 found: $(which python3)"
    python3 --version
else
    echo "✗ Python3 not found!"
    echo "Please install Python 3.6 or later"
    exit 1
fi

# Make script executable
chmod +x video2gif.py

echo ""
echo "Setup complete! Try running:"
echo "  ./video2gif.py --help"
echo ""
echo "Or test with a sample command:"
echo "  ./video2gif.py sample_video.mp4 --width 400 --fps 15"