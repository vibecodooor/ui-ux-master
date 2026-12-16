<p align="center">
  <a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/UI-UX-Master.mp4"><img src="media/cover.png" width="100%" alt="UI/UX Master. A design skill for coding agents. Download the 51-second trailer."></a>
</p>

<p align="center">
  <strong><a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/ui-ux-master.zip">Get the skill</a></strong>
  &nbsp; · &nbsp;
  <a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/Design-studies.html">Try the offline gallery</a>
  &nbsp; · &nbsp;
  <a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/UI-UX-Master.mp4">Trailer · 51s</a>
</p>

**UI/UX Master** gives a coding agent eight working examples and a way to judge its own designs. It starts with the task, picks a visual direction, then checks the result at real sizes.

## Pocket 35

```text
$ui-ux-master Design a landing page for a pocket film camera.
Let me compare finishes and see how the aperture works on desktop and mobile.
```

<a href="https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/Pocket-35.html">
  <picture>
    <source media="(prefers-reduced-motion: no-preference)" type="image/webp" srcset="media/pocket-35.webp">
    <img src="media/pocket-35.png" width="100%" alt="Pocket 35 film camera with three finishes. The preview shows the lens opening and closing, then the mobile layout.">
  </picture>
</a>

[Download the working page](https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/Pocket-35.html) and open it in a browser. Set the aperture to ƒ/11, then scroll back up. The camera and the close-up share [one SVG lens](ui-ux-master/assets/camera.html), so both show your setting.

## Try it

Download the [skill ZIP](https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/ui-ux-master.zip) and extract it. Copy the entire `ui-ux-master` folder into your agent's skills directory. The folder should contain [SKILL.md](ui-ux-master/SKILL.md) directly.

| Agent | Install location | Invoke |
| --- | --- | --- |
| Codex | `~/.agents/skills/ui-ux-master/` | `$ui-ux-master` |
| Claude Code | `~/.claude/skills/ui-ux-master/` | `/ui-ux-master` |

Start a new session and give the agent a concrete brief.

```text
$ui-ux-master Design a recipe editor for a folding phone.
Keep the ingredients visible while I write a step.
Fold the screen mid-sentence and check that I can keep typing.
```

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="media/still.jpg">
  <img src="media/studies.gif" width="100%" alt="A hiker saves a route, a field journal folds with its draft intact, a paper plane arrives, and a poster changes ink.">
</picture>

## Eight studies, eight decisions

Open the [single-file gallery](https://github.com/vibecodooor/ui-ux-master/releases/download/v1.1.0/Design-studies.html) in a browser. Everything runs locally. The examples use fictional data and keep edits in memory until you switch studies or reload.

| Study | What to try |
| --- | --- |
| [Pocket 35](ui-ux-master/assets/camera.html) · Product site | Change the finish, then narrow the viewport. The camera moves above the headline and keeps its color. |
| [Westward](ui-ux-master/assets/app.html) · Mobile | Save the hike and undo it. Notice how the elevation profile and the action share an edge. |
| [Field notes](ui-ux-master/assets/duo.html) · Foldable | Write a note at 900 px, switch to 390 px, then return to the same plant. |
| [Proof](ui-ux-master/assets/queue.html) · Desktop | Filter to jobs in review. Approve one and follow focus as the row disappears. |
| [Airletter](ui-ux-master/assets/sky.html) · Illustrated site | Start a postcard, dismiss it with Escape, then reopen it. |
| [Overprint](ui-ux-master/assets/print.html) · Print studio | Cycle through three ink pairings on the same piece of artwork. |
| [After Hours](ui-ux-master/assets/post.html) · Social | Inspect the paper-colored outline where the title overlaps the vinyl. |
| [The Lake Loop](ui-ux-master/assets/chart.html) · Data | Compare the tiny app profile with the annotated 1600 × 900 graphic. |

## Inside the skill

- [Visual system](ui-ux-master/references/system.md) and [shared CSS](ui-ux-master/assets/system.css) for type, color, spacing, and depth.
- [Interaction patterns](ui-ux-master/references/interaction.md) for focus, drafts, recovery, and layout changes.
- [Composition and export](ui-ux-master/references/graphics.md) for posters, charts, and feed crops.
- [Finish pass](ui-ux-master/references/finish.md) and [layout probe](ui-ux-master/scripts/inspect.js) for catching clipped labels, small targets, and uneven edges.
- [Practice briefs](ui-ux-master/references/briefs.md) for trying the skill on a different product.

## Run locally

Open [Gallery.html](ui-ux-master/Gallery.html) from a local checkout. The gallery needs no server, account, or API key. To package your changes, run the following from the repository root with Python 3 and a fresh output directory.

```sh
python3 bundle.py build
```

The optional checks require Python Playwright and its Chromium browser.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 verify.py build
python3 ui-ux-master/scripts/export.py build/images
```

The checks cover layout at 12 viewport sizes per study, large text, keyboard interaction, draft continuity, and the packaged gallery. Foldable checks simulate viewport changes. Hardware hinges and software keyboards need separate device tests.

## License and credits

The [trailer source](film/) includes the choreography, frame renderer, and original instrumental score. The film stages interactions with the bundled examples.

The design process draws on [Taste](https://github.com/Leonxlnx/taste-skill), the illustrated motion of [Gem](https://usegem.io/), and warm neobrutalism. The project uses the [MIT License](LICENSE). The bundled DM Sans font is distributed under the [SIL Open Font License](ui-ux-master/assets/OFL.txt).
