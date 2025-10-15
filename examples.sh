#!/bin/bash
#
# Example usage scripts for video2gif converter
# These demonstrate common use cases for research workflows

echo "Video2GIF Converter - Example Usage"
echo "=================================="

# Check if we have the converter
if [ ! -f "./video2gif.py" ]; then
    echo "Error: video2gif.py not found in current directory"
    exit 1
fi

echo ""
echo "Available examples:"
echo "1. Basic conversion"
echo "2. Research documentation"
echo "3. Presentation materials"
echo "4. Batch processing"
echo "5. Custom quality presets"
echo ""

read -p "Enter example number (1-5) or 'q' to quit: " choice

case $choice in
    1)
        echo ""
        echo "=== Example 1: Basic Conversion ==="
        echo "Convert a single video with moderate quality"
        echo ""
        echo "Command:"
        echo "./video2gif.py sample_video.mp4 --width 600 --fps 15"
        echo ""
        read -p "Run this example? (y/n): " run
        if [ "$run" = "y" ]; then
            ./video2gif.py sample_video.mp4 --width 600 --fps 15 --dry-run
        fi
        ;;
    
    2)
        echo ""
        echo "=== Example 2: Research Documentation ==="
        echo "High-quality GIFs for academic papers and documentation"
        echo ""
        echo "Command:"
        echo "./video2gif.py research_videos/*.mp4 \\"
        echo "    --width 800 --fps 15 --quality 30 \\"
        echo "    --output-dir documentation/ \\"
        echo "    --output-prefix 'fig_' \\"
        echo "    --optimize-palette --verbose"
        echo ""
        read -p "Run this example? (y/n): " run
        if [ "$run" = "y" ]; then
            mkdir -p documentation
            ./video2gif.py *.{mp4,avi,mov} \
                --width 800 --fps 15 --quality 30 \
                --output-dir documentation/ \
                --output-prefix 'fig_' \
                --optimize-palette --verbose --dry-run
        fi
        ;;
    
    3)
        echo ""
        echo "=== Example 3: Presentation Materials ==="
        echo "Create presentation-ready GIFs with time trimming"
        echo ""
        echo "Command:"
        echo "./video2gif.py demo_videos/*.mp4 \\"
        echo "    --start 10 --end 60 \\"
        echo "    --width 1000 --fps 20 --quality 20 \\"
        echo "    --output-dir presentations/ \\"
        echo "    --optimize-palette"
        echo ""
        read -p "Run this example? (y/n): " run
        if [ "$run" = "y" ]; then
            mkdir -p presentations
            ./video2gif.py *.mp4 \
                --start 10 --end 60 \
                --width 1000 --fps 20 --quality 20 \
                --output-dir presentations/ \
                --optimize-palette --dry-run
        fi
        ;;
    
    4)
        echo ""
        echo "=== Example 4: Batch Processing ==="
        echo "Process multiple videos with different settings"
        echo ""
        echo "Commands:"
        echo "# Small previews"
        echo "./video2gif.py videos/*.* --scale 0.3 --fps 8 --output-dir previews/ --output-suffix '_preview'"
        echo ""
        echo "# Medium quality"
        echo "./video2gif.py videos/*.* --width 600 --fps 12 --output-dir medium/ --output-suffix '_medium'"
        echo ""
        echo "# High quality"
        echo "./video2gif.py videos/*.* --width 1000 --fps 18 --quality 25 --output-dir high/ --output-suffix '_high'"
        echo ""
        read -p "Run this example? (y/n): " run
        if [ "$run" = "y" ]; then
            mkdir -p previews medium high
            
            echo "Creating small previews..."
            ./video2gif.py *.{mp4,avi,mov} --scale 0.3 --fps 8 --output-dir previews/ --output-suffix '_preview' --dry-run
            
            echo "Creating medium quality..."
            ./video2gif.py *.{mp4,avi,mov} --width 600 --fps 12 --output-dir medium/ --output-suffix '_medium' --dry-run
            
            echo "Creating high quality..."
            ./video2gif.py *.{mp4,avi,mov} --width 1000 --fps 18 --quality 25 --output-dir high/ --output-suffix '_high' --dry-run
        fi
        ;;
    
    5)
        echo ""
        echo "=== Example 5: Custom Quality Presets ==="
        echo "Different quality settings for different use cases"
        echo ""
        echo "Social Media (small, fast):"
        echo "./video2gif.py video.mp4 --width 400 --fps 10 --quality 70 --no-optimize-palette"
        echo ""
        echo "Web Documentation (balanced):"
        echo "./video2gif.py video.mp4 --width 600 --fps 12 --quality 50 --optimize-palette"
        echo ""
        echo "Research Publication (high quality):"
        echo "./video2gif.py video.mp4 --width 800 --fps 18 --quality 25 --optimize-palette"
        echo ""
        echo "Presentation (very high quality):"
        echo "./video2gif.py video.mp4 --width 1200 --fps 20 --quality 15 --optimize-palette"
        echo ""
        read -p "Run all presets on a sample file? (y/n): " run
        if [ "$run" = "y" ]; then
            mkdir -p quality_examples
            
            echo "Social media preset..."
            ./video2gif.py sample_video.mp4 --width 400 --fps 10 --quality 70 --no-optimize-palette --output-dir quality_examples/ --output-suffix '_social' --dry-run
            
            echo "Web documentation preset..."
            ./video2gif.py sample_video.mp4 --width 600 --fps 12 --quality 50 --optimize-palette --output-dir quality_examples/ --output-suffix '_web' --dry-run
            
            echo "Research publication preset..."
            ./video2gif.py sample_video.mp4 --width 800 --fps 18 --quality 25 --optimize-palette --output-dir quality_examples/ --output-suffix '_research' --dry-run
            
            echo "Presentation preset..."
            ./video2gif.py sample_video.mp4 --width 1200 --fps 20 --quality 15 --optimize-palette --output-dir quality_examples/ --output-suffix '_presentation' --dry-run
        fi
        ;;
    
    q)
        echo "Goodbye!"
        exit 0
        ;;
    
    *)
        echo "Invalid choice. Please run the script again."
        exit 1
        ;;
esac

echo ""
echo "Example complete! Check the output directories for results."
echo ""
echo "Note: Examples were run in dry-run mode. Remove --dry-run to actually convert files."
echo ""
echo "For more information, run: ./video2gif.py --help"