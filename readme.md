# Instagram Reel Transcriber

Download Instagram reels and transcribe them to text using either local Whisper.

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Make script executable
chmod +x instagram_transcriber.py
```

## Usage

```bash
# Basic usage (uses 'base' model)
python instagram_transcriber.py "https://www.instagram.com/reel/DR2G-CRkd5t/"

# Use better quality model (slower but more accurate)
python instagram_transcriber.py "https://www.instagram.com/reel/DR2G-CRkd5t/" --model medium

# Available models: tiny, base, small, medium, large
```

## Models Comparison

| Model  | Speed | Accuracy | Use Case |
|--------|-------|----------|----------|
| tiny   | Fast  | Basic    | Quick preview |
| base   | Fast  | Good     | Default choice |
| small  | Medium| Better   | Balanced |
| medium | Slow  | Great    | High quality |
| large  | Slower| Best     | Maximum accuracy |

## Output

- Video downloaded to `./downloads/`
- Transcript saved as `.txt` file
- Prints transcript to console

## Troubleshooting

**yt-dlp fails to download:**
- Instagram may require authentication for some reels
- Try updating: `pip install -U yt-dlp`

**Whisper installation issues:**
- Requires ffmpeg: `brew install ffmpeg` (Mac) or `apt install ffmpeg` (Linux)