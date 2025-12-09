#!/usr/bin/env python3
"""
Instagram Reel Transcriber
Downloads Instagram reels and transcribes audio to text
"""

import subprocess
import sys
from pathlib import Path
import argparse


def download_reel(url: str, output_dir: str = "./downloads") -> Path:
    """Download Instagram reel using yt-dlp"""
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    output_template = str(output_path / "%(id)s.%(ext)s")
    
    print(f"Downloading reel from {url}...")
    
    try:
        result = subprocess.run(
            [
                "yt-dlp",
                "-f", "best",
                "-o", output_template,
                url
            ],
            check=True,
            capture_output=True,
            text=True
        )
        
        # Find the downloaded file
        reel_id = url.split("/")[-2] if url.split("/")[-2] else url.split("/")[-3]
        video_files = list(output_path.glob(f"{reel_id}.*"))
        
        if video_files:
            print(f"✓ Downloaded: {video_files[0]}")
            return video_files[0]
        else:
            raise FileNotFoundError("Could not find downloaded file")
            
    except subprocess.CalledProcessError as e:
        print(f"Error downloading: {e.stderr}")
        sys.exit(1)


def transcribe_with_whisper(video_path: Path, model: str = "base") -> str:
    """Transcribe video using OpenAI Whisper"""
    print(f"\nTranscribing {video_path.name} using Whisper ({model} model)...")
    
    try:
        import whisper
        
        model_obj = whisper.load_model(model)
        result = model_obj.transcribe(str(video_path))
        
        return result["text"]
        
    except ImportError:
        print("Error: whisper not installed. Install with: pip install openai-whisper")
        sys.exit(1)



def main():
    parser = argparse.ArgumentParser(description='Download and transcribe Instagram reels')
    parser.add_argument('url', help='Instagram reel URL')
    parser.add_argument('--method', choices=['whisper'], default='whisper',
                       help='Transcription method (default: whisper)')
    parser.add_argument('--model', default='base',
                       help='Whisper model size: tiny, base, small, medium, large (default: base)')
    parser.add_argument('--output', default='./downloads', help='Output directory')
    
    args = parser.parse_args()
    
    # Download reel
    video_path = download_reel(args.url, args.output)
    
    # Transcribe
    if args.method == 'whisper':
        transcript = transcribe_with_whisper(video_path, args.model)

    # Save transcript
    transcript_path = video_path.with_suffix('.txt')
    transcript_path.write_text(transcript.strip())
    
    print(f"\n✓ Transcript saved to: {transcript_path}")
    print("\n" + "="*50)
    print("TRANSCRIPT:")
    print("="*50)
    print(transcript.strip())
    print("="*50)


if __name__ == "__main__":
    main()