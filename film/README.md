# One brief

This trailer was made for version 3.1. The three pages in it, and the numbers, come from that version.

[Watch it in the browser](https://vibecodooor.github.io/ui-ux-master/watch.html) · [Download 1080p](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/UI-UX-Master.mp4)

The trailer runs for 52 seconds. The five characters of UI/UX turn into a soda, a camera, a squeegee, a valley and an agate, one on each beat. Someone types a brief, and the page that came back is used on camera. Two more briefs follow. The audit finds the mistakes on a card and confirms the repair. Then the same three briefs appear without and with the skill, side by side. All six pages are the [published trial results of version 3.1](../benchmark/3.1.md), recorded without edits. After that the examples fill the screen, one after another.

## What is real

[capture.py](capture.py) opens each page in Chromium on a Mac’s own graphics chip, moves a real mouse, presses real keys and saves the browser’s frames at normal speed. Four things are not part of the pages:

- The arrow cursor is drawn on top.
- The title was made for this film. [title.html](title.html) draws the letters in WebGL2, without a model file or a photo, and `capture.py` saves one exact frame at a time. Its materials come from five of the examples.
- The blue room, the captions and the prompt box belong to the film.
- The folding phone is a frame that changes width. [fold.html](fold.html) puts Field notes inside it while the typing continues.

The spacing lines come from [the skill’s own script](../ui-ux-master/scripts/spacing.js). Both bakery pages are measured against the same scale, although only one of them was asked to use it. The gap counts come from [the trial results](../benchmark/results-3.1.json), and the build stops if they differ. The terminal shows what the audit prints for [the worked example](../audit/), with the output folder and window size left out of the command. We planted those mistakes and corrected the card by hand.

The eleven examples took many rounds of work. The film says so and never presents them as the result of one prompt.

[index.html](index.html) is the cut, built with [HyperFrames](https://github.com/heygen-com/hyperframes) and GSAP. [score.py](score.py) synthesizes the 120 BPM music. Every cut lands on a beat.

## Build it

You need a Mac, Python 3.11 or newer, Node, FFmpeg with libx264 and AAC, and img2webp. Choose a new folder. Nothing is played aloud.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install numpy playwright "Pillow>=13"
python3 -m playwright install chromium
python3 film/build.py movie
python3 film/pictures.py media
```

`build.py` records the pages, renders the cut and writes the 1080p film, the smaller web version and the README loop. Drawing the title takes most of the time. After the first build, add `--drawn movie/cut/shots` and a new output folder to use it again. Real input varies slightly with browser timing, so look at each take before you publish one.
