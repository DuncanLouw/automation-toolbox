# zip-to-gif

Turns zip files full of numbered animation frames (`000001.jpg`, `000002.jpg`, ...) into looping GIFs. One zip in, one GIF out.

![Bouncing ball GIF](demo.gif)

*This GIF was made by the script from [example/bouncing_ball.zip](example/bouncing_ball.zip).*

## Needs

Python 3.10+ and Pillow. From the repository root:

```
pip install -r requirements.txt
```

## Usage

1. Put your zip files in `input/`.
2. From this folder, run:
   ```
   python zip_to_gif.py
   ```
3. The GIFs appear in `output/`, named after their zip.

More options:

```
python zip_to_gif.py example                       # try it on the example zip
python zip_to_gif.py path/to/zips -o path/to/gifs  # use other folders
python zip_to_gif.py -d 100                        # show each frame for 100 ms (default 50)
```

## Details

- Frames can be `.jpg`, `.jpeg` or `.png`, at the top of the zip or inside a folder in it.
- Frames are sorted by number, so `frame2.png` comes before `frame10.png`.
- A zip with no frames in it, or a file that isn't really a zip, is skipped with a message.
