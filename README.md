# Music Video Creator

Create a music video by combining your song (audio) with a photo (image).

## What it does

- Takes an audio file (MP3, WAV, etc.)
- Takes an image file (JPG, PNG, etc.)
- Creates a video clip with the audio synced to the image
- Outputs an MP4 file

## Requirements

- Python 3.8+
- FFmpeg (installed on your system)

## Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install FFmpeg:
   - **Mac**: `brew install ffmpeg`
   - **Windows**: Download from https://ffmpeg.org/download.html or `choco install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

## Usage

```bash
python create_video.py --audio your_song.mp3 --image your_photo.jpg --output music_video.mp4
```

### Options
- `--audio`: Path to your audio file (required)
- `--image`: Path to your image file (required)
- `--output`: Output video filename (default: `output.mp4`)
- `--width`: Video width in pixels (default: 1920)
- `--height`: Video height in pixels (default: 1080)

## Example

```bash
python create_video.py --audio song.mp3 --image photo.jpg --output my_music_video.mp4
```

The video will be created in the current directory.
