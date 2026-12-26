# UI/UX Master

**The design skill for your coding agent.** Say what you need in a sentence. Your agent draws three first screens, finishes the best one, then uses it the way your customers will and repairs what fails.

**[Watch the 52-second trailer](https://vibecodooor.github.io/ui-ux-master/watch.html)** · [Try the live examples](https://vibecodooor.github.io/ui-ux-master/) · [See the 4.1 foldable tests](benchmark/fold/README.md)

```sh
npx skills add vibecodooor/ui-ux-master
```

<a href="https://vibecodooor.github.io/ui-ux-master/"><img src="media/six.jpg" width="100%" alt="Six first screens: a folding kayak at a jetty, a yellow page for piano lessons with a playable keyboard, late rents beside open repairs, a night app that shows whose turn it is, climbing walls that fill with holds, and a restaurant bill cut into one color per friend"></a>

*Six sentences went in, and these pages came back. Nobody edited them.* [Press them yourself, and see the same six made without the skill](https://vibecodooor.github.io/ui-ux-master/)

## Use it

Start a new session after installing and ask for what you want. The skill loads when the task is design work.

```text
Make a website for my piano lessons.
Adults who have never played should dare to book a first lesson.
```

To call it by name, type `/ui-ux-master` in Claude Code or `$ui-ux-master` in Codex.

It works best when your agent can run Python with [Playwright](https://playwright.dev/python/) and Pillow, because it looks at its own pages. Ask it to install both. With [Blender](https://www.blender.org) on your computer it can also render product pictures, such as the kayak above.

## What happens to your sentence

1. **The answer comes first.** Who opens this, what do they want to know in five seconds, and what goes wrong on a bad day?
2. **Three first screens.** Each starts from something else about your subject, with its own typeface and color.
3. **One survives.** The agent puts all three on one sheet and drops every draft a stranger can’t read.
4. **It gets finished.** Your own entries, saved on the device. Undo. The empty list and the very long name.
5. **It gets used.** Every control, then forty presses in a row, then a reload. A second script measures contrast, clipped text, tap targets and spacing.
6. **Someone new judges it, twice.** They hear nothing about the idea. The agent repairs what they name.
7. **The first draft gets a last word.** If it had something the finished page lost, that comes back.

![Three first screens for the folding kayak on phone and desktop](media/drafts.jpg)

*The sheet from the kayak session. It chose A.*

## Same model, same sentence

We wrote six briefs and locked them away before we rewrote the skill. Then a fresh session of Claude Opus 5.6 built each one, once without the skill and once with it. Gemini 4 Neon and GPT-6.3 Astra used both pages without knowing which was which. They chose the page made with the skill in **eleven of the twelve comparisons**. Two of those choices were close.

| Brief | Without the skill | With the skill | Neon chose | Astra chose |
| --- | --- | --- | --- | --- |
| Make a landing page for Plover, a folding kayak that fits in a backpack. People don't believe it's a real boat, so convince them. | [![A paddler in an orange and white kayak on a misty lake](benchmark/kayak/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/kayak/without.html) | [![A paddler beside a jetty with a bus stop and a backpack](benchmark/kayak/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/kayak/with.html) | **With**, clear | **With**, clear |
| Make a website for my piano lessons. Adults who have never played should dare to book a first lesson. | [![A pink piano with an open music book above its keys](benchmark/piano/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/piano/without.html) | [![A yellow page above a keyboard with five numbered keys](benchmark/piano/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/piano/with.html) | **With**, clear | **With**, clear |
| I manage 14 rental apartments alone. Make a page that shows me which rents are late and which repairs are open. | [![Three dark houses with lit windows above a list of late rents](benchmark/rent/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/rent/without.html) | [![Late rents in yellow beside open repairs in pink](benchmark/rent/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/rent/with.html) | **With**, clear | **With**, clear |
| Make a phone app for new parents who share the night shifts. They need to know whose turn it is and when the baby last ate. | [![Two phones with an embroidered bed and a swaddled baby](benchmark/night/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/night/without.html) | [![A bed from above with one lit side and the time since the last feed](benchmark/night/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/night/with.html) | **With**, clear | **With**, clear |
| Make a dashboard for our climbing gym's front desk. I need to see how full each area is and check people in fast. | [![Climbing walls with holds in green, amber and red above a list of people](benchmark/climb/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/climb/without.html) | [![Six climbing walls above very large numbers of free places](benchmark/climb/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/climb/with.html) | **With**, slight | **With**, clear |
| Make a phone app for splitting a restaurant bill with friends when everyone had something different. | [![A bill marked with highlighter pens](benchmark/bill/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/bill/without.html) | [![A bill cut into one colored column per friend](benchmark/bill/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/bill/with.html) | Without, clear | **With**, slight |

- **Why it won.** The pages keep what you enter, show the whole answer on the first screen and finish the job. Reviewers often praised the drawing on the pages made without the skill, and called some of them the prettier ones.
- **What it costs.** A page took 33 minutes instead of 11 on average. The model wrote 2.7 times as much and read about five times as much. Part of the gain is that extra work.
- **What came before.** Version 3.1 won 3 of 12 comparisons in an earlier round with other briefs. We rewrote the skill from the start. Three separate rewrites and two merged versions came before this one.
- **What we can’t say.** Six briefs with one page per side are a small sample, the reviewers are models, and we wrote the briefs ourselves. On four more briefs that another model wrote after the skill was finished, it won 7 of 8.

[All twenty pages, every review, the rule we set beforehand and the limits](benchmark/)

## What is inside

[SKILL.md](ui-ux-master/SKILL.md) is the entry point. Your agent opens only what the job needs.

| | |
| --- | --- |
| Guides | [Tools](ui-ux-master/references/tool.md) · [Pages](ui-ux-master/references/page.md) · [Phone apps](ui-ux-master/references/phone.md) · [Folding phones](ui-ux-master/references/fold.md) · [Posts, posters and charts](ui-ux-master/references/graphic.md) · [Pictures](ui-ux-master/references/picture.md) · [Numbers and traps](ui-ux-master/references/craft.md) · [Briefs for a judge](ui-ux-master/references/judge.md) |
| Scripts | [look.py](ui-ux-master/scripts/look.py) compares drafts, presses every control and plays a whole day · [audit.py](ui-ux-master/scripts/audit.py) measures the page · [fold.py](ui-ux-master/scripts/fold.py) checks a page as the phone opens and closes · [studio.py](ui-ux-master/scripts/studio.py) renders products in Blender · [face.py](ui-ux-master/scripts/face.py) puts a typeface into the page |
| Typefaces | Archivo, Big Shoulders, Bricolage Grotesque, DM Sans, Fredoka, Literata and Martian Mono, all free to use |

**What version 4.0 tested.** The comparisons above cover tools, web pages and phone apps. They did not cover foldable screens, posts, posters, charts or changes to an existing product. Version 3.1 had longer guides for foldables, motion, print and light. You can still [read them](https://github.com/vibecodooor/ui-ux-master/tree/v3.1.0/ui-ux-master/references).

## An audit you can repeat

| Before | After | What changed |
| --- | --- | --- |
| ![Review card with five mistakes](audit/before.png) | ![The corrected card](audit/after.png) | ![Changed pixels in pink](audit/diff.png) |

We planted five mistakes in this card. The [audit](audit/) found all five and reports them as seven findings. With `--states` it also operates every choice and slider, and reports text that changes its size or weight and controls that move. It can compare a page with a screenshot you approved earlier.

Your agent runs the scripts for you. To run them by hand, you need Python 3.11 or newer. Open a terminal in the installed skill folder, for example `~/.claude/skills/ui-ux-master`.

```sh
python3 -m venv ~/.ui-audit
source ~/.ui-audit/bin/activate
python3 -m pip install playwright "Pillow>=13"
python3 -m playwright install chromium
python3 scripts/look.py use ~/ui-checks/states page.html
python3 scripts/audit.py page.html --out ~/ui-checks/audit --states
```

### Folding phones in 4.1

Across four new briefs, Astra and Neon chose the 4.1 page in **seven of eight blind comparisons** against 4.0. They split on Movie night. Neon preferred the way the poster and list fit together when the phone opened. Astra preferred the private voting turns and the way the app helped two people settle on a film.

[Explore all eight pages, fold screenshots and reviews](benchmark/fold/README.md) · [See the method and the mistakes we reproduced](benchmark/fold/method.md)

Try a local prototype with sample data. The [folding guide](ui-ux-master/references/fold.md) shows how to keep a selection, a reading position and a half-written note when a phone opens.

```sh
python3 scripts/fold.py ~/ui-checks/fold.png page.html
```

Open the sheet and look for the main action in each window. Red lines mark the crease. Chromium simulates the window sizes and safe areas. Keyboard views are crops.

## Eleven examples from version 3

We refined these by hand over many rounds. Each is one HTML file without a library. [Open the gallery](https://vibecodooor.github.io/ui-ux-master/examples/Gallery.html) and touch them, or [watch the trailer](https://vibecodooor.github.io/ui-ux-master/watch.html) we made for version 3.1.

| | |
| --- | --- |
| [![Rind, a can of blood orange soda](media/rind.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/rind.html) | [![Pocket 35, a film camera in orange leather](media/pocket-35.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/camera.html) |
| **Rind** · Flick to the next flavor | **Pocket 35** · Turn the camera |
| [![Pinefall, a cabin on a lake at dusk](media/pinefall.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/pinefall.html) | [![Westward, a hike on a relief map](media/westward.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/app.html) |
| **Pinefall** · Drag the sun across the day | **Westward** · Walk the trail |
| [![Airletter, a paper plane above the clouds](media/airletter.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/sky.html) | [![Overprint, a pear appearing where wet ink crosses the first color](media/overprint.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/print.html) |
| **Airletter** · Write a note and let it fly | **Overprint** · Print a pear from two inks |
| [![Field notes, an agate beside a list of minerals](media/field-notes.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/duo.html) | [![Proof, a print queue beside a light table](media/proof.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/queue.html) |
| **Field notes** · Turn a stone, then fold the phone | **Proof** · Move the loupe |
| [![Vesper, a red lamp above an open book in a blue room](media/vesper.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/lamp.html) | [![The Lake Loop, a mountain cut open along a hike](media/lake-loop.jpg)](https://vibecodooor.github.io/ui-ux-master/examples/assets/chart.html) |
| **Vesper** · Pull the lamp closer | **The Lake Loop** · A chart you can read as a mountain |

The eleventh is [After Hours](https://vibecodooor.github.io/ui-ux-master/examples/assets/post.html), a poster lit by one lamp.

<details>
<summary><strong>Install by hand, or download the files</strong></summary>

Extract the [skill ZIP](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/ui-ux-master.zip) and move the whole `ui-ux-master` folder to `~/.claude/skills/` for Claude Code or `~/.agents/skills/` for Codex. Keep SKILL.md, references, assets and scripts together.

Single files that open without a server: [gallery](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Design-studies.html) · [Rind](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Rind.html) · [Pocket 35](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Pocket-35.html) · [Pinefall](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Pinefall.html) · [Westward](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Westward.html) · [Airletter](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Airletter.html) · [Overprint](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Overprint.html) · [Field notes](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Field-notes.html) · [Proof](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Proof.html) · [Vesper](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/Vesper.html) · [After Hours](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/After-Hours.html) · [The Lake Loop](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/The-Lake-Loop.html) · [trailer in 1080p](https://github.com/vibecodooor/ui-ux-master/releases/latest/download/UI-UX-Master.mp4)

</details>

<details>
<summary><strong>Build and test this repository</strong></summary>

You need Python 3.11 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install playwright "Pillow>=13"
python3 -m playwright install chromium
python3 bundle.py build
python3 verify.py build
python3 audit/sky.py
python3 benchmark/replay.py build/replay
python3 examples/export.py build/images
```

The suite uses the skill’s own scripts on a page with planted faults and on a clean one, opens every example at 29 window sizes, and tries the front page with all twelve test pages. To run one part, add `--only` and its name, such as `--only skill`, `--only lamp` or `--only front`. [How the trailer is made](film/).

</details>

## License

Code and examples are [MIT](LICENSE). The typefaces ship under the [SIL Open Font License](ui-ux-master/assets/fonts/OFL.txt). The skill draws on [Taste](https://github.com/Leonxlnx/taste-skill), the illustrated motion of [Gem](https://usegem.io/) and warm neobrutalism. Products, people and figures in the examples are invented.
