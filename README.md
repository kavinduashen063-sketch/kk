# Pinterest Video Downloader

A small CLI helper to automatically download Pinterest videos by URL.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Download a single video:

```bash
python pinterest_downloader.py "https://www.pinterest.com/pin/1234567890/" --output downloads
```

Download multiple videos:

```bash
python pinterest_downloader.py \
  "https://www.pinterest.com/pin/1234567890/" \
  "https://www.pinterest.com/pin/9876543210/" \
  --output downloads
```

Download from a file (one URL per line):

```bash
python pinterest_downloader.py --input urls.txt --output downloads
```

## Notes

- This tool relies on `yt-dlp`, which supports Pinterest video extraction.
- Respect Pinterest's terms of service and only download content you have rights to use.
