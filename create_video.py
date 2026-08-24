#!/usr/bin/env python3
"""
Music Video Creator
Combine an audio file with an image to create a music video.
"""

import argparse
import sys
from pathlib import Path
from PIL import Image
from moviepy.editor import ImageClip, AudioFileClip


def create_music_video(audio_path, image_path, output_path, width=1920, height=1080):
    """
    Create a music video from an audio file and an image.
    
    Args:
        audio_path: Path to the audio file (MP3, WAV, etc.)
        image_path: Path to the image file (JPG, PNG, etc.)
        output_path: Path for the output video file
        width: Video width in pixels
        height: Video height in pixels
    """
    
    # Validate input files exist
    if not Path(audio_path).exists():
        print(f"Error: Audio file '{audio_path}' not found")
        sys.exit(1)
    
    if not Path(image_path).exists():
        print(f"Error: Image file '{image_path}' not found")
        sys.exit(1)
    
    try:
        print(f"Loading audio: {audio_path}")
        audio = AudioFileClip(audio_path)
        duration = audio.duration
        print(f"Audio duration: {duration:.2f} seconds")
        
        print(f"Loading image: {image_path}")
        # Load and resize image to match video dimensions
        img = Image.open(image_path)
        img_resized = img.resize((width, height), Image.Resampling.LANCZOS)
        # Save resized image to temporary location
        temp_img = ".temp_image.png"
        img_resized.save(temp_img)
        
        # Create video clip from image, duration matches audio
        video = ImageClip(temp_img).set_duration(duration)
        video = video.resize((width, height))
        
        # Add audio to video
        video = video.set_audio(audio)
        
        print(f"Creating video: {output_path}")
        # Write the video file
        video.write_videofile(
            output_path,
            fps=24,
            codec='libx264',
            audio_codec='aac',
            verbose=False,
            logger=None
        )
        
        # Clean up
        Path(temp_img).unlink(missing_ok=True)
        audio.close()
        video.close()
        
        print(f"✓ Music video created successfully: {output_path}")
        
    except Exception as e:
        print(f"Error creating video: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Create a music video by combining audio with an image"
    )
    parser.add_argument(
        "--audio",
        required=True,
        help="Path to audio file (MP3, WAV, FLAC, etc.)"
    )
    parser.add_argument(
        "--image",
        required=True,
        help="Path to image file (JPG, PNG, etc.)"
    )
    parser.add_argument(
        "--output",
        default="music_video.mp4",
        help="Output video file path (default: music_video.mp4)"
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1920,
        help="Video width in pixels (default: 1920)"
    )
    parser.add_argument(
        "--height",
        type=int,
        default=1080,
        help="Video height in pixels (default: 1080)"
    )
    
    args = parser.parse_args()
    
    create_music_video(
        args.audio,
        args.image,
        args.output,
        args.width,
        args.height
    )


if __name__ == "__main__":
    main()
