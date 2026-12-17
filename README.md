# automation-toolbox

Small scripts I wrote to get rid of repetitive tasks on my PC: extracting piles of zip files, turning frame dumps into GIFs, converting images, copying browser settings between profiles, and a few AutoHotkey shortcuts I use every day.

![A GIF made by zip-to-gif](zip-to-gif/demo.gif)

## Tools

| Tool | Language | What it does |
|---|---|---|
| [batch-unzip](batch-unzip/) | Python | Extracts every zip in a folder, each into its own subfolder |
| [zip-to-gif](zip-to-gif/) | Python | Turns zips of numbered animation frames into looping GIFs |
| [webp-to-png](webp-to-png/) | Python | Converts WebP images, including animated ones, to PNG |
| [vivaldi-settings-copy](vivaldi-settings-copy/) | Python | Copies Vivaldi shortcuts, themes and layout from one profile to another |
| [autoclicker](autoclicker/) | AutoHotkey | Auto-clicker you switch on and off with F8 |
| [key-remaps](key-remaps/) | AutoHotkey | Everyday shortcuts and per-app key remaps |

Each tool has its own folder with a README explaining how to use it.

## Getting started

The Python tools need Python 3.10 or newer. zip-to-gif and webp-to-png also need Pillow:

```
git clone https://github.com/DuncanLouw/automation-toolbox.git
cd automation-toolbox
pip install -r requirements.txt
```

The three file tools work the same way: put your files in the tool's `input/` folder, run the script, and the results land in its `output/` folder.

```
python zip-to-gif/zip_to_gif.py
```

You can also point a tool at any folder:

```
python batch-unzip/batch_unzip.py "C:/Downloads/zips" -o "C:/Downloads/extracted"
```

Run any script with `--help` to see its options. Whatever you put in `input/` or `output/` is ignored by git, so your own files never end up in the repository.

The AutoHotkey scripts need [AutoHotkey v1.1](https://www.autohotkey.com/) on Windows. Double-click a `.ahk` file to run it.

## How these were made

batch-unzip and webp-to-png started out as Power Automate Desktop flows. I later rewrote them in Python so they're easier to share, run and change. I used an AI assistant (Claude) to help write the Python versions, tidy up the other scripts and write these READMEs.
