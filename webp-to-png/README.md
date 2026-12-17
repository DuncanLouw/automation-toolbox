# webp-to-png

Converts `.webp` images to `.png`. Animated WebP files become animated PNGs (APNG), so no frames are lost, and transparency is kept.

## Needs

Python 3.10+ and Pillow. From the repository root:

```
pip install -r requirements.txt
```

## Usage

1. Put your `.webp` files in `input/`.
2. From this folder, run:
   ```
   python webp_to_png.py
   ```
3. The PNGs appear in `output/` with the same names.

More options:

```
python webp_to_png.py path/to/webps -o path/to/pngs  # use other folders
python webp_to_png.py --overwrite                    # convert again even if the PNG exists
```

## Details

- Images that already have a PNG in the output folder are skipped.
- Files that can't be read as images are skipped with a message.
- This started as a Power Automate Desktop flow, which I later rewrote in Python.
