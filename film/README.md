# Bloom

[Watch in the browser](https://vibecodooor.github.io/ui-ux-master/watch.html) · [Download the 1080p master](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/UI-UX-Master.mp4)

The film runs for 80 seconds. It opens on Pocket 35, Rind, Pinefall, Overprint and Airletter. At 00:47 the pages give way to three phones, a wide journal and a print queue. A vinyl poster, a trail profile and a pixel audit close the reel.

[Capture](capture.py) uses Chromium’s screencast frames, actual mouse and keyboard inputs, and a visible pointer dot. The pages run their own motion. Frames are sampled onto a 30 fps timeline. The final canvas is 1920 × 1080. The desktop recordings are 1280 × 720 or 1120 × 630 CSS px. The phones are 390 × 844. The three phone clips run side by side.

[HyperFrames and GSAP](titles/index.html) animate the titles, flower and audit comparison. [FFmpeg](cut.py) assembles the takes with [an original 120 BPM instrumental](score.py). [The README loop](preview.py) takes five seconds each from the camera, citrus and workshop recordings. The [older 65-second film](https://github.com/vibecodooor/ui-ux-master/tree/v1.2.0/film) used scripted animation overrides.

## Rebuild

Run from the repository root with Python 3, Node, FFmpeg with libx264 and AAC, and img2webp. Choose a fresh movie directory. The scripts do not play audio.

```sh
python3 -m pip install numpy playwright
python3 -m playwright install chromium
mkdir -p movie/titles
npm install --prefix movie/tools --ignore-scripts gsap@3.14.2
cp movie/tools/node_modules/gsap/dist/gsap.min.js movie/titles/
cp film/titles/index.html ui-ux-master/assets/dm.woff2 audit/before.png audit/after.png movie/titles/
npx --yes hyperframes@0.10.15 render movie/titles --workers 3 --fps 30 --output "$PWD/movie/titles.mp4"
python3 film/capture.py movie/shots
python3 film/score.py movie/score.wav
python3 film/cut.py movie
python3 film/preview.py movie
ffmpeg -i movie/UI-UX-Master.mp4 -vf scale=1280:720 -c:v libx264 -preset fast -crf 21 -movflags +faststart -c:a aac -b:a 144k movie/bloom.mp4
```

Replaying real inputs varies slightly with browser timing. Check the interaction states and text in each take. The published master decodes to 2,400 frames, 80 seconds of H.264 video and stereo AAC. Integrated loudness measured −16.6 LUFS and true peak −3.5 dBFS.
