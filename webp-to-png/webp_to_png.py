"""Convert .webp images to .png.

Animated WebP files become animated PNGs (APNG), so no frames are lost.
Images that already have a PNG in the output folder are skipped.

Usage:
    python webp_to_png.py                                 # input/ -> output/ next to this script
    python webp_to_png.py path/to/webps                   # PNGs still go to output/
    python webp_to_png.py path/to/webps -o path/to/pngs --overwrite
"""

import argparse
from pathlib import Path

from PIL import Image, UnidentifiedImageError

SCRIPT_DIR = Path(__file__).resolve().parent


def webp_to_png(webp_path, png_path):
    with Image.open(webp_path) as img:
        animated = getattr(img, "is_animated", False)
        img.save(png_path, "PNG", save_all=animated)
    note = " (animated)" if animated else ""
    print(f"Converted {webp_path.name} -> {png_path.name}{note}")


def main():
    parser = argparse.ArgumentParser(description="Convert .webp images to .png.")
    parser.add_argument("input", nargs="?", type=Path, default=SCRIPT_DIR / "input",
                        help="folder with the .webp files (default: input/ next to this script)")
    parser.add_argument("-o", "--output", type=Path, default=SCRIPT_DIR / "output",
                        help="folder for the PNGs (default: output/ next to this script)")
    parser.add_argument("--overwrite", action="store_true",
                        help="convert again even if the PNG already exists")
    args = parser.parse_args()

    if not args.input.is_dir():
        raise SystemExit(f"Folder not found: {args.input}")
    args.output.mkdir(parents=True, exist_ok=True)

    webp_files = sorted(p for p in args.input.iterdir() if p.suffix.lower() == ".webp")
    if not webp_files:
        print(f"No .webp files in {args.input}")
        return

    converted = 0
    for webp_path in webp_files:
        png_path = args.output / f"{webp_path.stem}.png"
        if png_path.exists() and not args.overwrite:
            print(f"Skipped {webp_path.name} (PNG already exists)")
            continue
        try:
            webp_to_png(webp_path, png_path)
            converted += 1
        except (UnidentifiedImageError, OSError) as error:
            print(f"Skipped {webp_path.name} (could not read it: {error})")

    print(f"\nDone: converted {converted} of {len(webp_files)} images into {args.output}")


if __name__ == "__main__":
    main()
