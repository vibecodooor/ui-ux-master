# Bloom

[Download the 65-second trailer](https://github.com/vibecodooor/ui-ux-master/releases/download/v1.2.0/UI-UX-Master.mp4)

The opening cover stacks three prints from the collection. A typed brief leads into Westward and its elevation chart. Field notes collapses into one pane. Airletter opens a postcard and Overprint switches inks. At 00:26 a new brief introduces [Pocket 35](../ui-ux-master/assets/camera.html). The camera changes finish, the lens stops down, and the site breaks into three phone views. At 00:41, [Pinefall](../ui-ux-master/assets/pinefall.html) moves through three times of day. At 00:48, [Rind](../ui-ux-master/assets/rind.html) cycles through three flavors. Proof approves a job and reverses it. A rotating record takes the film back to the flower on the cover.

[stage.html](stage.html) defines the composition. [timeline.js](timeline.js) drives the example pages at 30 frames per second. The shots use scripted inputs and animated overlays. The film shows the intended interactions and does not record an agent generating a product in real time.

## Render

Run from the repository root with Python 3, Playwright Chromium, NumPy, and FFmpeg with libx264 and AAC. The commands write to a fresh directory and never play sound.

```sh
python3 -m pip install numpy playwright
python3 -m playwright install chromium
python3 film/render.py movie --stills
python3 film/render.py movie
python3 film/score.py movie/bloom.wav
ffmpeg -nostdin -n -i movie/picture.mp4 -i movie/bloom.wav \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k \
  -map_metadata -1 -movflags +faststart movie/UI-UX-Master.mp4
```

[score.py](score.py) synthesizes the music, keystrokes, taps, and transitions at 48 kHz. The arrangement uses a 120 BPM pulse and a fixed noise seed. The deck uses the bundled DM Sans font and a system serif for the journal. Serif metrics and antialiasing can vary by platform.
