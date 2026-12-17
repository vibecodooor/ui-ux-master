# UI/UX Master

One skill for agents that design websites, apps, foldable interfaces, posters and graphics. Give it a brief. It picks a visual direction, builds the interaction and checks the rendered result.

<p align="center">
  <strong><a href="https://vibecodooor.github.io/ui-ux-master/">Try all ten designs</a></strong> &nbsp; · &nbsp;
  <a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/ui-ux-master.zip">Get the skill</a> &nbsp; · &nbsp;
  <a href="https://vibecodooor.github.io/ui-ux-master/watch.html">Watch Bloom · 80s</a> &nbsp; · &nbsp;
  <a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/Design-studies.html">Offline gallery</a>
</p>

<a href="https://vibecodooor.github.io/ui-ux-master/watch.html">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" type="image/webp" srcset="media/preview.webp">
    <img src="media/cover.png" width="100%" alt="UI/UX Master. Watch a camera lens close, drag a can of soda and pull two colors of ink.">
  </picture>
</a>

*15 seconds of the actual pages.* [Watch the full film](https://vibecodooor.github.io/ui-ux-master/watch.html) · [Download 1080p](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/UI-UX-Master.mp4) · [How we filmed it](film/)

## Give it a brief

Download the [skill ZIP](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/ui-ux-master.zip). Extract the entire `ui-ux-master` folder into your agent’s skills directory. Keep [SKILL.md](ui-ux-master/SKILL.md), the references, assets and scripts together. Start a new session.

| Agent | Install location | Invoke |
| --- | --- | --- |
| Codex | `~/.agents/skills/ui-ux-master/` | `$ui-ux-master` |
| Claude Code | `~/.claude/skills/ui-ux-master/` | `/ui-ux-master` |

```text
$ui-ux-master Design a folding phone recipe editor.
Keep the ingredients visible while I write a step.
Fold the screen mid-sentence and check that I can keep typing.
```

## Five websites you can play with

[![Pocket 35 in ember with an illustrated film camera and finish controls](media/pocket-35.png)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/camera.html)

**[Pocket 35](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/camera.html)** · Switch finishes, scroll to the lens and change aperture while the blades are still moving. [HTML](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/Pocket-35.html)

| [Rind](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/rind.html) | [Overprint](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/print.html) |
| --- | --- |
| [![Sparkling citrus with hand-drawn fruit and an orange can](media/rind.png)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/rind.html) | [![A flower screen print on butter yellow](media/overprint.png)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/print.html) |
| Drag the can or use the arrows. The tasting notes follow your choice. [HTML](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/Rind.html) | Change the poster ink, then scrub a second color across a print. [HTML](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/Overprint.html) |
| **[Pinefall](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/pinefall.html)** | **[Airletter](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/sky.html)** |
| [![Cabin beside a mountain lake at dusk](media/pinefall.png)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/pinefall.html) | [![A paper plane crossing an illustrated sky](media/airletter.png)](https://vibecodooor.github.io/ui-ux-master/ui-ux-master/assets/sky.html) |
| See the same cabin at dawn, dusk and night. [HTML](https://github.com/vibecodooor/ui-ux-master/releases/download/v2.0.0/Pinefall.html) | Start a postcard, dismiss it with Escape and reopen your draft. |

```text
$ui-ux-master Build a landing page for a pocket film camera.
Let me compare finishes and see what the aperture does.
Keep the controls still when the explanation wraps. Test reduced motion.
```

## Apps, posts and graphics

| [Field notes · Duo](https://vibecodooor.github.io/ui-ux-master/#duo) | [Proof · Desktop](https://vibecodooor.github.io/ui-ux-master/#queue) |
| --- | --- |
| [![Two panes with a poppy and its field notes](media/duo.png)](https://vibecodooor.github.io/ui-ux-master/#duo) | [![Print jobs with quantities, formats and review actions](media/queue.png)](https://vibecodooor.github.io/ui-ux-master/#queue) |
| Write a note at 900 px, switch to 390 px and keep typing. | Filter to jobs in review, approve one and undo it in Approved. |

[![A hiking app and its elevation chart, a print queue and a vinyl poster](media/examples.jpg)](https://vibecodooor.github.io/ui-ux-master/#app)

Save a hike in [Westward](https://vibecodooor.github.io/ui-ux-master/#app). Open the same trail as a [1600 × 900 chart](https://vibecodooor.github.io/ui-ux-master/#chart) or inspect the type over the records on the [After Hours poster](https://vibecodooor.github.io/ui-ux-master/#post). The studies use fictional data. Edits last until you change studies or reload.

## What changes with the skill?

Two fresh agent sessions got the same three briefs. Both versions completed the main task at both widths. A blind model reviewer preferred the guided design for each brief. Both phone notebooks hid recipe choices beyond the first view.

| Without the skill | With the skill |
| --- | --- |
| [![Plain workshop reservation form](benchmark/plain/studio-1280.png)](benchmark/plain/studio-1280.png) | [![The workshop panel uses overlapping ink circles and a four-seat counter](benchmark/guided/studio-1280.png)](benchmark/guided/studio-1280.png) |

[See the six unedited first drafts, prompts, failures and limitations](benchmark/). This small comparison has one run per condition.

## A pixel audit you can repeat

| Before | After | Pixel difference |
| --- | --- | --- |
| ![Print review card with five defects](audit/before.png) | ![Aligned card with separate buttons](audit/after.png) | ![Changed pixels highlighted in pink](audit/diff.png) |

The [worked audit](audit/) catches a 9 px alignment error, faint text, a clipped status, a small target and two overlapping buttons. The [audit command](ui-ux-master/scripts/audit.py) also compares screenshots against your own approved baseline. The [finish guide](ui-ux-master/references/finish.md) covers the checks that need an eye, including optical balance and text over moving artwork.

## One entry point, ten guides

[UI/UX Master](ui-ux-master/SKILL.md) loads the guides that fit the job. The examples, typeface and [shared CSS](ui-ux-master/assets/system.css) work offline.

| Design decision | Working guides |
| --- | --- |
| Give the product a distinct silhouette and hierarchy | [Direction](ui-ux-master/references/system.md) · [Warm neobrutalism](ui-ux-master/references/print.md) |
| Keep the task usable across layouts | [CSS](ui-ux-master/references/css.md) · [Product UX](ui-ux-master/references/interaction.md) · [Mobile and foldables](ui-ux-master/references/mobile.md) |
| Animate a decision or demonstrate a process | [Motion](ui-ux-master/references/motion.md) · [Interactive storytelling](ui-ux-master/references/story.md) |
| Compose the export and check the result | [Graphics](ui-ux-master/references/graphics.md) · [Pixel audit](ui-ux-master/references/finish.md) · [Critique](ui-ux-master/references/critique.md) |

[Practice briefs](ui-ux-master/references/briefs.md) · [Editable studies](ui-ux-master/assets/) · [Local gallery](ui-ux-master/Gallery.html)

## Build and verify

Open the local gallery directly or build the portable files with Python in a new directory. Browser checks and PNG exports use Playwright.

```sh
python3 bundle.py build
python3 -m pip install playwright "Pillow>=13"
python3 -m playwright install chromium
python3 verify.py build
python3 audit/sky.py
python3 ui-ux-master/scripts/export.py build/images
python3 ui-ux-master/scripts/audit.py ui-ux-master/assets/camera.html --out build/check
```

The suite checks 29 viewport sizes per study, large text, keyboard actions, motion and interruption, draft continuity, the release archive and both galleries. Foldable checks simulate viewport changes. Hardware hinges and software keyboards need separate device tests.

## License and credits

The work draws on [Taste](https://github.com/Leonxlnx/taste-skill), the illustrated motion of [Gem](https://usegem.io/) and warm neobrutalism. The examples and music are original. Code and studies use the [MIT License](LICENSE). DM Sans ships under the [SIL Open Font License](ui-ux-master/assets/OFL.txt).
