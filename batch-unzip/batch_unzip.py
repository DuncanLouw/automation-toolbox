"""Extract every .zip file in a folder, each into its own subfolder.

photos.zip -> output/photos/, music.zip -> output/music/, and so on.
Zips that were already extracted are skipped, so it's safe to run again
after adding new files.

Usage:
    python batch_unzip.py                                 # input/ -> output/ next to this script
    python batch_unzip.py path/to/zips                    # extracted folders still go to output/
    python batch_unzip.py path/to/zips -o path/to/extracted --overwrite
"""

import argparse
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent


def unzip_one(zip_path, destination, overwrite=False):
    if destination.exists() and not overwrite:
        print(f"Skipped {zip_path.name} (already extracted)")
        return False

    try:
        with zipfile.ZipFile(zip_path) as zip_ref:
            # extractall() drops '..' and absolute paths, so a zip can't write outside destination
            zip_ref.extractall(destination)
    except zipfile.BadZipFile:
        print(f"Skipped {zip_path.name} (not a valid zip file)")
        return False

    print(f"Extracted {zip_path.name} -> {destination}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Extract every .zip in a folder into its own subfolder.")
    parser.add_argument("input", nargs="?", type=Path, default=SCRIPT_DIR / "input",
                        help="folder with the .zip files (default: input/ next to this script)")
    parser.add_argument("-o", "--output", type=Path, default=SCRIPT_DIR / "output",
                        help="where the extracted folders go (default: output/ next to this script)")
    parser.add_argument("--overwrite", action="store_true",
                        help="extract again even if the folder already exists")
    args = parser.parse_args()

    if not args.input.is_dir():
        raise SystemExit(f"Folder not found: {args.input}")
    args.output.mkdir(parents=True, exist_ok=True)

    zip_files = sorted(p for p in args.input.iterdir() if p.suffix.lower() == ".zip")
    if not zip_files:
        print(f"No .zip files in {args.input}")
        return

    extracted = sum(unzip_one(z, args.output / z.stem, args.overwrite) for z in zip_files)
    print(f"\nDone: extracted {extracted} of {len(zip_files)} zip files into {args.output}")


if __name__ == "__main__":
    main()
