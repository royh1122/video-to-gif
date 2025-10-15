#!/usr/bin/env python3
"""
Video to GIF Converter

A comprehensive tool for converting videos to GIF format with extensive customization options.
Supports batch processing, multiple video formats, and professional-grade optimization.

Author: Research Video Processing Tool
"""

import argparse
import glob
import os
import sys
import subprocess
import json
from pathlib import Path
from typing import List, Optional, Tuple
import time


class VideoToGifConverter:
    """Main converter class handling video to GIF conversion with FFmpeg."""
    
    SUPPORTED_FORMATS = [
        '.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv', '.wmv', '.m4v', 
        '.3gp', '.mts', '.m2ts', '.ts', '.f4v', '.asf', '.rm', '.rmvb'
    ]
    
    def __init__(self, verbose: bool = False, dry_run: bool = False):
        self.verbose = verbose
        self.dry_run = dry_run
        self.ffmpeg_path = self._find_ffmpeg()
        
    def _find_ffmpeg(self) -> str:
        """Find FFmpeg executable in system PATH."""
        try:
            result = subprocess.run(['which', 'ffmpeg'], capture_output=True, text=True, check=True)
            return result.stdout.strip()
        except subprocess.CalledProcessError:
            print("ERROR: FFmpeg not found in PATH. Please install FFmpeg first.")
            print("Ubuntu/Debian: sudo apt install ffmpeg")
            print("macOS: brew install ffmpeg")
            print("Or download from: https://ffmpeg.org/download.html")
            sys.exit(1)
    
    def _log(self, message: str, force: bool = False):
        """Log message if verbose mode is enabled."""
        if self.verbose or force:
            print(f"[INFO] {message}")
    
    def get_video_info(self, video_path: str) -> dict:
        """Get video information using FFprobe."""
        cmd = [
            'ffprobe', '-v', 'quiet', '-print_format', 'json',
            '-show_format', '-show_streams', video_path
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return json.loads(result.stdout)
        except subprocess.CalledProcessError as e:
            raise ValueError(f"Could not get video info for {video_path}: {e}")
    
    def _calculate_dimensions(self, original_width: int, original_height: int, 
                            width: Optional[int], height: Optional[int], 
                            scale: Optional[float]) -> Tuple[int, int]:
        """Calculate output dimensions maintaining aspect ratio."""
        if scale:
            return int(original_width * scale), int(original_height * scale)
        
        if width and height:
            # Both specified - use exact dimensions (may change aspect ratio)
            return width, height
        elif width:
            # Scale height proportionally
            ratio = width / original_width
            return width, int(original_height * ratio)
        elif height:
            # Scale width proportionally
            ratio = height / original_height
            return int(original_width * ratio), height
        else:
            return original_width, original_height
    
    def _format_time(self, seconds: float) -> str:
        """Convert seconds to HH:MM:SS.mmm format."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"
    
    def _build_ffmpeg_command(self, input_path: str, output_path: str, **kwargs):
        """Build FFmpeg command with all options."""
        cmd = [self.ffmpeg_path]
        
        # Input file
        cmd.extend(['-i', input_path])
        
        # Time trimming
        if kwargs.get('start_time') is not None:
            cmd.extend(['-ss', self._format_time(kwargs['start_time'])])
        
        if kwargs.get('end_time') is not None:
            if kwargs.get('start_time') is not None:
                duration = kwargs['end_time'] - kwargs['start_time']
            else:
                duration = kwargs['end_time']
            cmd.extend(['-t', self._format_time(duration)])
        
        # Video filters
        filters = []
        
        # Scale filter
        if (kwargs.get('scale') and kwargs['scale'] != 1.0) or kwargs.get('width') or kwargs.get('height'):
            if kwargs.get('scale') and kwargs['scale'] != 1.0:
                width = f"iw*{kwargs['scale']}"
                height = f"ih*{kwargs['scale']}"
            else:
                width = kwargs.get('width', -1)
                height = kwargs.get('height', -1)
            filters.append(f"scale={width}:{height}")
        
        # FPS filter
        if kwargs.get('fps'):
            filters.append(f"fps={kwargs['fps']}")
        
        # Palette generation for better colors
        if kwargs.get('optimize_palette', True):
            if filters:
                palette_filter = ','.join(filters) + ',palettegen'
            else:
                palette_filter = 'palettegen'
            
            # Two-pass conversion with palette
            palette_path = output_path + '_palette.png'
            
            # First pass: generate palette
            palette_cmd = cmd.copy()
            if filters:
                palette_cmd.extend(['-vf', ','.join(filters) + ',palettegen'])
            else:
                palette_cmd.extend(['-vf', 'palettegen'])
            palette_cmd.extend(['-y', palette_path])
            
            # Second pass: use palette
            if filters:
                main_filter = ','.join(filters) + f'[x];[x][1:v]paletteuse'
            else:
                main_filter = '[0:v][1:v]paletteuse'
            
            final_cmd = [self.ffmpeg_path]
            if kwargs.get('start_time') is not None:
                final_cmd.extend(['-ss', self._format_time(kwargs['start_time'])])
            final_cmd.extend(['-i', input_path])
            if kwargs.get('end_time') is not None:
                if kwargs.get('start_time') is not None:
                    duration = kwargs['end_time'] - kwargs['start_time']
                else:
                    duration = kwargs['end_time']
                final_cmd.extend(['-t', self._format_time(duration)])
            final_cmd.extend(['-i', palette_path])
            
            final_cmd.extend(['-lavfi', main_filter])
            
            final_cmd.extend(['-y', output_path])
            
            return palette_cmd, final_cmd, palette_path
        
        # Simple conversion without palette optimization
        if filters:
            cmd.extend(['-vf', ','.join(filters)])
        
        # Output quality settings
        if kwargs.get('quality'):
            # Quality: 1 (highest) to 100 (lowest)
            cmd.extend(['-q:v', str(kwargs['quality'])])
        
        # Loop settings
        loop_count = kwargs.get('loop', 0)  # 0 = infinite, -1 = no loop
        cmd.extend(['-loop', str(loop_count)])
        
        # Overwrite existing files
        cmd.extend(['-y'])
        
        # Output file
        cmd.append(output_path)
        
        return cmd
    
    def convert_video(self, input_path: str, output_path: str, **kwargs) -> bool:
        """Convert a single video to GIF."""
        self._log(f"Converting: {input_path} -> {output_path}")
        
        try:
            # Get video info
            video_info = self.get_video_info(input_path)
            
            # Find video stream
            video_stream = None
            for stream in video_info['streams']:
                if stream['codec_type'] == 'video':
                    video_stream = stream
                    break
            
            if not video_stream:
                raise ValueError("No video stream found")
            
            original_width = int(video_stream['width'])
            original_height = int(video_stream['height'])
            duration = float(video_info['format']['duration'])
            
            # Calculate display dimensions
            dar_str = video_stream.get('display_aspect_ratio', f'{original_width}:{original_height}')
            dar_num, dar_den = map(int, dar_str.split(':'))
            display_height = original_height
            display_width = round(original_height * dar_num / dar_den)
            
            # Check for rotation and adjust dimensions
            if 'tags' in video_stream and 'rotate' in video_stream['tags']:
                rotate_value = int(video_stream['tags']['rotate'])
                if rotate_value in [90, 270]:
                    display_width, display_height = display_height, display_width
            
            self._log(f"Display: {display_width}x{display_height}, Duration: {duration:.2f}s")
            
            # Validate time parameters
            start_time = kwargs.get('start_time', 0)
            end_time = kwargs.get('end_time')
            
            if start_time >= duration:
                raise ValueError(f"Start time {start_time}s exceeds video duration {duration}s")
            
            if end_time and end_time > duration:
                self._log(f"Warning: End time {end_time}s exceeds duration, using {duration}s")
                kwargs['end_time'] = duration
            
            # Calculate dimensions based on display
            new_width, new_height = self._calculate_dimensions(
                display_width, display_height,
                kwargs.get('width'), kwargs.get('height'), kwargs.get('scale')
            )
            
            kwargs['width'] = new_width
            kwargs['height'] = new_height
            
            self._log(f"Output: {new_width}x{new_height}")
            
            # Build FFmpeg command
            cmd_result = self._build_ffmpeg_command(input_path, output_path, **kwargs)
            
            if isinstance(cmd_result, tuple):
                # Two-pass conversion with palette
                palette_cmd, main_cmd, palette_path = cmd_result
                
                if self.dry_run:
                    print("DRY RUN - Would execute:")
                    print("Pass 1:", ' '.join(palette_cmd))
                    print("Pass 2:", ' '.join(main_cmd))
                    return True
                
                # Execute palette generation
                self._log("Generating color palette...")
                subprocess.run(palette_cmd, check=True, capture_output=not self.verbose)
                
                # Execute main conversion
                self._log("Converting with optimized palette...")
                subprocess.run(main_cmd, check=True, capture_output=not self.verbose)
                
                # Clean up palette file
                if os.path.exists(palette_path):
                    os.remove(palette_path)
            else:
                # Single-pass conversion
                if self.dry_run:
                    print("DRY RUN - Would execute:", ' '.join(cmd_result))
                    return True
                
                subprocess.run(cmd_result, check=True, capture_output=not self.verbose)
            
            # Show file size
            if os.path.exists(output_path):
                size_mb = os.path.getsize(output_path) / (1024 * 1024)
                self._log(f"Output size: {size_mb:.2f} MB", force=True)
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"ERROR: FFmpeg failed for {input_path}: {e}")
            return False
        except Exception as e:
            print(f"ERROR: {e}")
            return False
    
    def batch_convert(self, input_patterns: List[str], output_dir: str, **kwargs) -> Tuple[int, int]:
        """Convert multiple videos with progress tracking."""
        # Collect all input files
        input_files = []
        for pattern in input_patterns:
            if os.path.isfile(pattern):
                input_files.append(pattern)
            else:
                # Handle glob patterns
                matches = glob.glob(pattern, recursive=True)
                input_files.extend(matches)
        
        # Filter for supported formats
        video_files = []
        for file_path in input_files:
            if any(file_path.lower().endswith(ext) for ext in self.SUPPORTED_FORMATS):
                video_files.append(file_path)
        
        if not video_files:
            print("No supported video files found!")
            return 0, 0
        
        # Remove duplicates and sort
        video_files = sorted(list(set(video_files)))
        
        print(f"Found {len(video_files)} video files to convert")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        success_count = 0
        total_count = len(video_files)
        
        for i, input_path in enumerate(video_files, 1):
            # Generate output filename
            base_name = Path(input_path).stem
            output_name = kwargs.get('output_prefix', '') + base_name + kwargs.get('output_suffix', '') + '.gif'
            output_path = os.path.join(output_dir, output_name)
            
            print(f"\n[{i}/{total_count}] Processing: {base_name}")
            
            start_time = time.time()
            if self.convert_video(input_path, output_path, **kwargs):
                success_count += 1
                elapsed = time.time() - start_time
                print(f"✓ Completed in {elapsed:.1f}s")
            else:
                print(f"✗ Failed")
        
        return success_count, total_count


def main():
    parser = argparse.ArgumentParser(
        description="Convert videos to GIF with extensive customization options",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic conversion
  python video2gif.py video.mp4

  # Custom size and fps
  python video2gif.py video.mp4 --width 800 --fps 15

  # Batch convert with time trimming
  python video2gif.py *.mp4 --start 10 --end 30 --output-dir gifs/

  # High quality with custom output
  python video2gif.py video.mp4 --scale 0.5 --fps 20 --quality 10 --optimize-palette

Supported formats: mp4, avi, mov, mkv, webm, flv, wmv, m4v, 3gp, mts, m2ts, ts, f4v, asf, rm, rmvb
        """
    )
    
    # Input/Output
    parser.add_argument('input', nargs='+', help='Input video files or patterns (supports wildcards)')
    parser.add_argument('-o', '--output-dir', default='.', help='Output directory (default: current)')
    parser.add_argument('--output-prefix', default='', help='Prefix for output filenames')
    parser.add_argument('--output-suffix', default='', help='Suffix for output filenames')
    
    # Dimensions
    parser.add_argument('-w', '--width', type=int, help='Output width in pixels')
    parser.add_argument('--height', type=int, help='Output height in pixels')
    parser.add_argument('-s', '--scale', type=float, help='Scale factor (0.5 = half size) - mutually exclusive with width/height')
    
    # Time trimming
    parser.add_argument('--start', type=float, default=0, help='Start time in seconds')
    parser.add_argument('--end', type=float, help='End time in seconds')
    
    # Quality settings
    parser.add_argument('--fps', type=int, default=10, help='Output frames per second (default: 10)')
    parser.add_argument('--quality', type=int, choices=range(1, 101), help='Quality 1-100 (1=best, 100=worst)')
    parser.add_argument('--loop', type=int, default=0, help='Loop count (0=infinite, -1=no loop)')
    
    # Optimization
    parser.add_argument('--optimize-palette', action='store_true', default=True, 
                       help='Use optimized color palette (default: enabled)')
    parser.add_argument('--no-optimize-palette', dest='optimize_palette', action='store_false',
                       help='Disable palette optimization')
    
    # Utility options
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('--dry-run', action='store_true', help='Show commands without executing')
    parser.add_argument('--version', action='version', version='Video2GIF Converter 1.0')
    
    args = parser.parse_args()
    
    # Create converter
    converter = VideoToGifConverter(verbose=args.verbose, dry_run=args.dry_run)
    
    # Convert arguments to kwargs
    kwargs = {
        'width': args.width,
        'height': args.height,
        'scale': args.scale,
        'start_time': args.start if args.start > 0 else None,
        'end_time': args.end,
        'fps': args.fps,
        'quality': args.quality,
        'loop': args.loop,
        'optimize_palette': args.optimize_palette,
        'output_prefix': args.output_prefix,
        'output_suffix': args.output_suffix,
    }
    
    # Remove None values
    kwargs = {k: v for k, v in kwargs.items() if v is not None}
    
    if len(args.input) == 1 and os.path.isfile(args.input[0]):
        # Single file conversion
        input_path = args.input[0]
        base_name = Path(input_path).stem
        output_name = args.output_prefix + base_name + args.output_suffix + '.gif'
        output_path = os.path.join(args.output_dir, output_name)
        
        os.makedirs(args.output_dir, exist_ok=True)
        
        success = converter.convert_video(input_path, output_path, **kwargs)
        sys.exit(0 if success else 1)
    else:
        # Batch conversion
        success_count, total_count = converter.batch_convert(args.input, args.output_dir, **kwargs)
        
        print(f"\nConversion complete: {success_count}/{total_count} successful")
        if success_count < total_count:
            print(f"Failed: {total_count - success_count} files")
            sys.exit(1)


if __name__ == '__main__':
    main()