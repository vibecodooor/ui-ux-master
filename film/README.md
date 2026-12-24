# One brief

[Watch it in the browser](https://vibecodooor.github.io/ui-ux-master/watch.html) · [Download 1080p](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/UI-UX-Master.mp4)

The trailer runs for 52 seconds. A brief is typed, and the page that came back is used on camera. Two more briefs follow. The audit finds the mistakes on a card and confirms the repair. Then the same three briefs appear without and with the skill, side by side. All six pages are the [published trial results](../benchmark/), recorded without edits. The rest shows a look for each product and a note that survives a fold.

## What is real

[capture.py](capture.py) opens each page in Chromium, moves a real mouse, presses real keys and saves the browser's own frames. The arrow cursor is the only thing added to a page. [fold.html](fold.html) puts Field notes in a device that changes width while the typing continues. The spacing lines come from [the skill's own script](../ui-ux-master/scripts/spacing.js). Both bakery pages are measured against the same scale, although only one of them was asked to use it. The terminal shows what the audit prints for [the worked example](../audit/), with the output folder and window size left out of the command. We planted those mistakes and corrected the card by hand. The gap counts come from [the trial results](../benchmark/results.json), and the build stops if they differ.

We showed each cut to a model that knew nothing about the project. It understood the first one only at second 15 and asked for a side-by-side comparison. It understood the second at once, called the repair the best part and wanted it sooner. It understood this third cut at second 0 and named the install command. It still wants to see one unbroken agent session, from the prompt to a repaired defect. That would be the next film.

The ten example designs took many rounds of work. The film never presents them as the result of one prompt.

[index.html](index.html) is the cut, built with [HyperFrames](https://github.com/heygen-com/hyperframes) and GSAP. [score.py](score.py) synthesizes the 120 BPM music. Every cut lands on a beat.

## Build it

You need Python 3.11 or newer, Node, FFmpeg with libx264 and AAC, and img2webp. Choose a new folder. Nothing is played aloud.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install numpy playwright "Pillow>=13"
python3 -m playwright install chromium
python3 film/build.py movie
python3 film/pictures.py media
```

`build.py` records the pages, renders the cut and writes the 1080p film, the smaller web version and the README loop. Real input varies slightly with browser timing, so look at each take before you publish one.
