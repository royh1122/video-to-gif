# Video to GIF Converter

A comprehensive command-line tool for converting videos to high-quality GIF files with extensive customization options. Perfect for research documentation, presentations, and social media content.

## Features

- 🎥 **Multiple Format Support**: mp4, avi, mov, mkv, webm, flv, wmv, m4v, 3gp, mts, m2ts, ts, f4v, asf, rm, rmvb
- 🔄 **Batch Processing**: Convert multiple files at once with glob patterns
- 🎨 **Smart Optimization**: Automatic palette generation for better colors and smaller file sizes
- 📏 **Flexible Sizing**: Scale by width, height, percentage, or maintain aspect ratio
- 🔄 **Aspect Ratio Handling**: Proper display aspect ratio (DAR) calculation for correct proportions
- ↩️ **Rotation Support**: Automatic handling of video rotation metadata for portrait/landscape videos
- ⏱️ **Time Trimming**: Extract specific segments from videos
- 🎛️ **Quality Control**: Customizable FPS, quality settings, and loop options
- 💻 **Professional Output**: Progress tracking, verbose logging, and dry-run mode

## Installation

### Prerequisites

1. **Python 3.6+** (usually pre-installed on Linux/macOS)
2. **FFmpeg** (required for video processing)

### Installing FFmpeg

```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS (with Homebrew)
brew install ffmpeg

# Or download from: https://ffmpeg.org/download.html
```

### Setup

1. Clone or download this tool:
```bash
cd /path/to/gif_convert/
```

2. Make scripts executable:
```bash
chmod +x video2gif.py setup.sh
```

3. Run setup to verify dependencies:
```bash
./setup.sh
```

4. (Optional) Install Python enhancements:
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```bash
# Convert a single video
./video2gif.py video.mp4

# Custom size and frame rate
./video2gif.py video.mp4 --width 800 --fps 15

# Extract a 10-second clip starting at 30 seconds
./video2gif.py video.mp4 --start 30 --end 40 --width 600
```

### Batch Processing

```bash
# Convert all MP4 files in current directory
./video2gif.py *.mp4 --output-dir gifs/

# Convert all videos with custom settings
./video2gif.py **/*.{mp4,avi,mov} --width 500 --fps 12 --optimize-palette

# Research workflow: process multiple formats
./video2gif.py research_videos/*.* --start 10 --end 60 --width 800 --output-prefix "demo_"
```

## Advanced Usage

### Sizing Options

```bash
# Scale by width (maintains aspect ratio)
./video2gif.py video.mp4 --width 800

# Scale by height (maintains aspect ratio)  
./video2gif.py video.mp4 --height 600

# Scale by percentage
./video2gif.py video.mp4 --scale 0.5

# Exact dimensions (may distort)
./video2gif.py video.mp4 --width 800 --height 600
```

### Quality and Optimization

```bash
# High quality with slower encoding
./video2gif.py video.mp4 --quality 10 --fps 20 --optimize-palette

# Fast conversion with lower quality
./video2gif.py video.mp4 --quality 80 --fps 8 --no-optimize-palette

# Control looping
./video2gif.py video.mp4 --loop -1  # No loop
./video2gif.py video.mp4 --loop 5   # Loop 5 times
./video2gif.py video.mp4 --loop 0   # Infinite loop (default)
```

### Time Trimming

```bash
# Start at 1 minute, end at 1 minute 30 seconds
./video2gif.py video.mp4 --start 60 --end 90

# First 30 seconds only
./video2gif.py video.mp4 --end 30

# Skip first 10 seconds, take rest
./video2gif.py video.mp4 --start 10
```

### Output Control

```bash
# Custom output directory and naming
./video2gif.py video.mp4 --output-dir results/ --output-prefix "study_" --output-suffix "_v1"

# Results in: results/study_video_v1.gif
```

## Command Line Reference

### Required Arguments
- `input`: Video file(s) or patterns (supports wildcards like `*.mp4` or `**/*.{mp4,avi}`)

### Optional Arguments

#### Input/Output
- `-o, --output-dir DIR`: Output directory (default: current directory)
- `--output-prefix TEXT`: Prefix for output filenames
- `--output-suffix TEXT`: Suffix for output filenames

#### Sizing (mutually exclusive)
- `-w, --width PIXELS`: Output width in pixels
- `-h, --height PIXELS`: Output height in pixels  
- `-s, --scale FACTOR`: Scale factor (e.g., 0.5 for half size)

#### Time Control
- `--start SECONDS`: Start time in seconds
- `--end SECONDS`: End time in seconds

#### Quality Settings
- `--fps NUMBER`: Frames per second (default: 10)
- `--quality 1-100`: Quality level (1=best, 100=worst)
- `--loop NUMBER`: Loop count (0=infinite, -1=no loop, default: 0)

#### Optimization
- `--optimize-palette`: Use optimized color palette (default: enabled)
- `--no-optimize-palette`: Disable palette optimization

#### Utility
- `-v, --verbose`: Verbose output with progress details
- `--dry-run`: Show commands without executing
- `--version`: Show version information

## Examples for Research Workflows

### 1. Creating Documentation GIFs

```bash
# Convert demonstration videos to documentation-ready GIFs
./video2gif.py demos/*.mp4 \
    --width 800 \
    --fps 15 \
    --quality 30 \
    --output-dir documentation/ \
    --output-prefix "fig_" \
    --optimize-palette
```

### 2. Processing Experiment Results

```bash
# Extract key moments from experiment recordings
./video2gif.py experiments/*.avi \
    --start 120 --end 180 \
    --width 600 \
    --fps 12 \
    --output-dir results/ \
    --output-suffix "_key_moment" \
    --verbose
```

### 3. Creating Presentation Materials

```bash
# High-quality GIFs for academic presentations
./video2gif.py presentation_videos/*.{mp4,mov} \
    --width 1000 \
    --fps 20 \
    --quality 20 \
    --output-dir presentation_gifs/ \
    --optimize-palette
```

### 4. Social Media Previews

```bash
# Quick previews for social media
./video2gif.py highlights/*.mp4 \
    --scale 0.4 \
    --fps 10 \
    --quality 70 \
    --start 5 --end 15 \
    --output-dir social/ \
    --output-prefix "preview_"
```

### 5. Batch Processing with Different Settings

```bash
# Process all videos with multiple output versions
for quality in 20 50 80; do
    ./video2gif.py source_videos/*.mp4 \
        --width 600 \
        --quality $quality \
        --output-dir "quality_${quality}/" \
        --output-suffix "_q${quality}"
done
```

## File Size Optimization Tips

1. **Resolution**: Lower width/height = smaller files
   - Web use: 400-600px width
   - Documentation: 600-800px width
   - Presentations: 800-1200px width

2. **Frame Rate**: Lower FPS = smaller files
   - Smooth motion: 15-20 FPS
   - General use: 10-12 FPS
   - File size priority: 6-8 FPS

3. **Quality Settings**: Higher numbers = smaller files
   - High quality: 10-30
   - Balanced: 40-60
   - Small files: 70-90

4. **Palette Optimization**: Always use `--optimize-palette` unless speed is critical

5. **Time Trimming**: Extract only necessary segments

## Troubleshooting

### Common Issues

**"FFmpeg not found"**
- Install FFmpeg using your system's package manager
- Ensure `ffmpeg` is in your PATH

**"No video stream found"**
- File may be corrupted or in an unsupported format
- Try with a different video file

**Large file sizes**
- Reduce resolution with `--width` or `--scale`
- Lower FPS with `--fps`
- Increase quality number (lower quality)
- Enable palette optimization

**Slow conversion**
- Disable `--optimize-palette` for faster processing
- Reduce resolution
- Process shorter clips

### Getting Help

```bash
# Show all available options
./video2gif.py --help

# Test commands without executing
./video2gif.py video.mp4 --width 400 --dry-run

# Verbose output for debugging
./video2gif.py video.mp4 --verbose
```

## Technical Details

- **Engine**: FFmpeg for video processing
- **Palette**: Two-pass conversion with optimized color palettes
- **Formats**: Supports all major video formats via FFmpeg
- **Aspect Ratio**: Proper handling of display aspect ratio (DAR) for correct proportions
- **Rotation**: Automatic detection and correction of video rotation metadata
- **Performance**: Parallel processing for batch operations
- **Quality**: Professional-grade output suitable for research and presentation

## License

This tool is provided as-is for research and educational purposes. FFmpeg is required and subject to its own licensing terms.