# UI/UX Master

**The design skill for your coding agent.** Describe the app, site or graphic you want. Your agent finds a look that fits the product, builds it on one spacing scale, then opens it in a browser and fixes what is off.

```sh
npx skills add vibecodooor/ui-ux-master
```

<a href="https://vibecodooor.github.io/ui-ux-master/watch.html">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" type="image/webp" srcset="media/loop.webp">
    <img src="media/cover.jpg" width="100%" alt="UI/UX Master in five letters of soda, a camera, a squeegee, a mountain lake and agate. Then a typed brief for a desk fan, the page an agent built from it, and an audit that finds the mistakes planted on a card and confirms the repair.">
  </picture>
</a>

*Three briefs and the pages that came back, unedited.* [Watch the trailer](https://vibecodooor.github.io/ui-ux-master/watch.html) (52 seconds, with music) · Try the [fan](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/with.html), the [bakery](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/with.html) and the [tide app](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/with.html)

## Use it

Start a new session after installing and ask for what you want. The skill loads when the task is design work.

```text
Make a landing page for Hush, a quiet desk fan.
Let people try the three speeds. Make it look premium.
```

It also works on a screen you already have.

```text
Audit the settings page at phone and desktop width.
Keep our design. Fix the spacing and anything that is hard to tap.
```

To call it by name, type `/ui-ux-master` in Claude Code or `$ui-ux-master` in Codex.

## What happens to your brief

1. **It finds a look for this product.** Two different compositions, then the one that suits the subject. Your existing design system comes first when there is one.
2. **It declares one scale.** “Premium” and “clean” become a short list of gaps and text sizes that a script can check.
3. **It builds the behavior.** Undo, drafts that survive a fold, animation you can interrupt, and a still version for people who turn motion off.
4. **It checks the rendered page.** The audit measures contrast, clipped text, tap targets, crooked edges and stray gaps, then your agent fixes them and checks again.

## Eleven examples to take apart

[Open the gallery](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/Gallery.html) and touch them. The light, the leather, the water and the paper are drawn live in the browser. Each example is one HTML file without a library, and we refined every one over many rounds.

| | |
| --- | --- |
| [![Rind, a can of blood orange soda](media/rind.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/rind.html) | [![Pocket 35, a film camera in orange leather](media/pocket-35.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/camera.html) |
| **Rind** · Flick to the next flavor | **Pocket 35** · Turn the camera |
| [![Pinefall, a cabin on a lake at dusk](media/pinefall.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/pinefall.html) | [![Westward, a hike on a relief map](media/westward.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/app.html) |
| **Pinefall** · Drag the sun across the day | **Westward** · Walk the trail |
| [![Airletter, a paper plane above the clouds](media/airletter.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/sky.html) | [![Overprint, a pear appearing where wet ink crosses the first color](media/overprint.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/print.html) |
| **Airletter** · Write a note and let it fly | **Overprint** · Print a pear from two inks |
| [![Field notes, an agate beside a list of minerals](media/field-notes.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/duo.html) | [![Proof, a print queue beside a light table](media/proof.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/queue.html) |
| **Field notes** · Turn a stone, then fold the phone | **Proof** · Move the loupe |
| [![Vesper, a red lamp above an open book in a blue room](media/vesper.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/lamp.html) | [![The Lake Loop, a mountain cut open along a hike](media/lake-loop.jpg)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/chart.html) |
| **Vesper** · Pull the lamp closer | **The Lake Loop** · A chart you can read as a mountain |

The eleventh is [After Hours](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/post.html), a poster lit by one lamp.

When the agent builds something like this, the [light guide](ui-ux-master/references/light.md) tells it how to light one object well, keep text readable over it, stop drawing when nothing moves and show a still picture on a device without a graphics chip.

## Same model, same brief

| Without the skill | With the skill |
| --- | --- |
| ![A bakery dashboard with its gaps drawn, many of them coral](media/gaps-without.png) | ![A bakery dashboard with every gap drawn in blue](media/gaps-with.png) |
| 17 different gap sizes | 6 different gap sizes |

Blue gaps follow the scale. Coral gaps miss it. We gave three briefs to six fresh sessions of Claude Opus 5.6, half of them with the skill, and published every page unedited.

- Pages made with the skill used fewer gap sizes every time: 11 instead of 32, 6 instead of 17, 7 instead of 14.
- The audit found controls lower than 44 px on one page made without the skill, and a button that moves when you press it on another. It found nothing on the three pages made with it.
- Two AI reviewers compared the pairs without knowing which was which. The skill’s page won **two of the six** comparisons, both by a slight margin. The reviewers split on the fan and on the tide app, and both preferred the bakery page made without the skill.
- What both of them criticized is now a check in the skill. We have not repeated the test since.

The model designs well on its own. The skill makes the result consistent and checked. Three briefs are a small sample. [Open all six pages, the reviews and the limits](benchmark/).

## One scale, drawn on the page

![Every gap in the Proof print queue drawn in blue with its size](media/spacing.png)

Press **Show spacing** in the gallery, or add `--spacing` to the audit, and every gap appears with its size. Blue is on the scale. Coral falls between two steps.

The scale starts from six public design systems. Carbon, Atlassian and Fluent publish different steps, and nine of them appear in all three: 2, 4, 8, 12, 16, 24, 32, 40 and 48. Apple publishes no general spacing scale. Five of the six publish breakpoints, and no two sets match. So the [layout standards guide](ui-ux-master/references/standards.md) helps your agent pick one system for the project and stay with it.

We measured our own examples in a browser at two window sizes. The ten in version 2.0 used 40 different gaps and 37 text sizes up to 40 px. The eleven here use 19 and 9. Ten of those gaps are steps of the scale. The others place things inside full-screen scenes.

## An audit you can repeat

| Before | After | What changed |
| --- | --- | --- |
| ![Review card with five mistakes](audit/before.png) | ![The corrected card](audit/after.png) | ![Changed pixels in pink](audit/diff.png) |

We planted five mistakes in this card. The [audit](audit/) found all five and reports them as seven findings. It reads text over a picture from the rendered pixels, at the scroll position where that text is strongest. With `--states` it also operates every choice and slider, and reports text that changes its size or weight and controls that move. It can compare a page with a screenshot you approved earlier. Composition, balance and taste still need an eye, and the [finish guide](ui-ux-master/references/finish.md) says where to look.

Your agent runs the audit for you. To run it by hand, you need Python 3.11 or newer. Open a terminal in the installed skill folder, for example `~/.claude/skills/ui-ux-master`.

```sh
python3 -m venv ~/.ui-audit
source ~/.ui-audit/bin/activate
python3 -m pip install playwright "Pillow>=13"
python3 -m playwright install chromium
python3 scripts/audit.py http://localhost:3000 --out ~/ui-checks/first --spacing --states
```

## What is inside

[SKILL.md](ui-ux-master/SKILL.md) is the entry point. Your agent opens only the guides a task needs.

| | |
| --- | --- |
| Look | [Direction](ui-ux-master/references/system.md) · [Real light](ui-ux-master/references/light.md) · [Ink and paper](ui-ux-master/references/print.md) · [Graphics](ui-ux-master/references/graphics.md) |
| Layout | [Standards](ui-ux-master/references/standards.md) · [CSS](ui-ux-master/references/css.md) · [Mobile and foldables](ui-ux-master/references/mobile.md) |
| Behavior | [Product UX](ui-ux-master/references/interaction.md) · [Motion](ui-ux-master/references/motion.md) · [Interactive storytelling](ui-ux-master/references/story.md) |
| Finish | [Pixel audit](ui-ux-master/references/finish.md) · [Critique](ui-ux-master/references/critique.md) · [Practice briefs](ui-ux-master/references/briefs.md) |

The guides and examples work offline, typeface included.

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
python3 ui-ux-master/scripts/export.py build/images
```

The suite opens every example at 29 window sizes and checks large text, keyboard use, every choice, interrupted motion, drafts, the scale, text over pictures, the front page and the release files. To run one part, add `--only` and its name, such as `--only lamp` or `--only front`. Folding is simulated by changing the window. Real hinges and software keyboards need a device. [How the trailer is made](film/).

</details>

## License

Code and examples are [MIT](LICENSE). DM Sans ships under the [SIL Open Font License](ui-ux-master/assets/OFL.txt). The skill draws on [Taste](https://github.com/Leonxlnx/taste-skill), the illustrated motion of [Gem](https://usegem.io/) and warm neobrutalism. Products, people and figures in the examples are invented. Apple, Google, Microsoft, IBM, Atlassian and Ant Group have no part in this project.
