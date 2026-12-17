"""Turn zip files of animation frames into GIFs.

Every .zip in the input folder becomes one .gif in the output folder.
The frames inside each zip are used in filename order (000001.jpg, 000002.jpg, ...).

Usage:
    python zip_to_gif.py                                  # input/ -> output/ next to this script
    python zip_to_gif.py path/to/zips                     # GIFs still go to output/
    python zip_to_gif.py path/to/zips -o path/to/gifs -d 80
"""

import argparse
import re
import tempfile
import zipfile
from pathlib import Path

from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
FRAME_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def natural_key(path):
    """Sort 'frame2.png' before 'frame10.png' (plain sorting would not)."""
    return [int(part) if part.isdigit() else part.lower()
            for part in re.split(r"(\d+)", path.name)]


def zip_to_gif(zip_path, output_gif_path, duration=50):
    with tempfile.TemporaryDirectory() as temp_dir:
        with zipfile.ZipFile(zip_path, "r") as zip_ref:
            zip_ref.extractall(temp_dir)

        # Frames can sit at the top of the zip or inside a folder in it
        image_files = sorted(
            (p for p in Path(temp_dir).rglob("*") if p.suffix.lower() in FRAME_EXTENSIONS),
            key=natural_key,
        )

        if not image_files:
            print(f"No .jpg or .png frames found in {zip_path.name}, skipped")
            return False

        frames = []
        for image_file in image_files:
            with Image.open(image_file) as img:
                frames.append(img.convert("RGB"))

        frames[0].save(
            output_gif_path,
            save_all=True,
            append_images=frames[1:],
            duration=duration,
            loop=0,
        )
        print(f"Created {output_gif_path.name} ({len(frames)} frames)")
        return True


def main():
    parser = argparse.ArgumentParser(description="Turn zip files of animation frames into GIFs.")
    parser.add_argument("input", nargs="?", type=Path, default=SCRIPT_DIR / "input",
                        help="folder with the .zip files (default: input/ next to this script)")
    parser.add_argument("-o", "--output", type=Path, default=SCRIPT_DIR / "output",
                        help="folder for the GIFs (default: output/ next to this script)")
    parser.add_argument("-d", "--duration", type=int, default=50,
                        help="time each frame is shown, in milliseconds (default: 50)")
    args = parser.parse_args()

    if not args.input.is_dir():
        raise SystemExit(f"Folder not found: {args.input}")
    args.output.mkdir(parents=True, exist_ok=True)

    zip_files = sorted(p for p in args.input.iterdir() if p.suffix.lower() == ".zip")
    if not zip_files:
        print(f"No .zip files in {args.input}")
        return

    created = 0
    for zip_path in zip_files:
        gif_path = args.output / f"{zip_path.stem}.gif"
        try:
            if zip_to_gif(zip_path, gif_path, args.duration):
                created += 1
        except zipfile.BadZipFile:
            print(f"{zip_path.name} is not a valid zip file, skipped")

    print(f"\nDone: {created} of {len(zip_files)} zip files turned into GIFs in {args.output}")


if __name__ == "__main__":
    main()
