# batch-unzip

Extracts every `.zip` file in a folder, each into its own subfolder named after the zip:

```
input/photos.zip   ->  output/photos/
input/music.zip    ->  output/music/
```

Zips that were already extracted are skipped, so you can keep adding zips to the folder and run it again.

## Needs

Python 3.10+. No extra packages.

## Usage

1. Put your zip files in `input/`.
2. From this folder, run:
   ```
   python batch_unzip.py
   ```
3. The extracted folders appear in `output/`.

More options:

```
python batch_unzip.py path/to/zips -o path/to/extracted  # use other folders
python batch_unzip.py --overwrite                        # extract again even if the folder exists
```

## Details

- Files that aren't real zips are skipped with a message.
- A zip can't write files outside its own folder: Python's `zipfile` drops `..` and absolute paths when extracting.
- This started as a Power Automate Desktop flow, which I later rewrote in Python.
