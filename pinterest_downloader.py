#!/usr/bin/env python3
import argparse
import pathlib
import sys
from typing import Iterable, List

from yt_dlp import YoutubeDL


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download Pinterest videos by URL using yt-dlp."
    )
    parser.add_argument(
        "urls",
        nargs="*",
        help="Pinterest pin URLs to download.",
    )
    parser.add_argument(
        "--input",
        "-i",
        type=pathlib.Path,
        help="Path to a text file containing URLs (one per line).",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=pathlib.Path,
        default=pathlib.Path("downloads"),
        help="Output directory (default: downloads).",
    )
    return parser.parse_args()


def load_urls(args: argparse.Namespace) -> List[str]:
    urls: List[str] = []
    if args.input:
        if not args.input.exists():
            raise FileNotFoundError(f"Input file not found: {args.input}")
        urls.extend(
            line.strip()
            for line in args.input.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    urls.extend(args.urls)
    deduped = list(dict.fromkeys(urls))
    if not deduped:
        raise ValueError("No URLs provided. Pass URLs or use --input.")
    return deduped


def download_videos(urls: Iterable[str], output_dir: pathlib.Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    ydl_opts = {
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": False,
    }
    with YoutubeDL(ydl_opts) as ydl:
        for url in urls:
            ydl.download([url])


def main() -> int:
    args = parse_args()
    try:
        urls = load_urls(args)
        download_videos(urls, args.output)
    except Exception as exc:  # noqa: BLE001
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
