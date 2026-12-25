# A print card with five defects

These are hand-authored test fixtures. The buttons demonstrate layout only.

| Before | After | Changed pixels |
| --- | --- | --- |
| ![Misaligned title, faint text and clipped label](before.png) | ![Aligned card with separate actions](after.png) | ![Changes marked in pink](diff.png) |
| [Source](before.html) · [Findings](before.json) | [Source](after.html) · [Findings](after.json) | [Pixel report](diff.json) |

At 390 × 560 CSS px and 1× scale, the title was 9 px off the shared left edge. The edition label measured 1.94:1 against white. A 14 px parent cut off the review status. Revise measured 33.2 px high and overlapped Approve by 20 px. The audit returns seven findings for these five mistakes, because the 9 px margin and the −20 px margin also miss the declared spacing scale.

The repair restores the shared edge, darkens the edition label, lets the status size itself, and gives both actions a separate full-height target. All seven findings cleared. The intentional redesign changed 13,698 pixels. Two captures of the corrected card on the same machine matched exactly.

## Repeat the check

Run from the repository root with Python, Playwright Chromium and Pillow. Use fresh output paths. The first and third commands should return status 1.

```sh
python3 ui-ux-master/scripts/audit.py audit/before.html --widths 390 --height 560 --out build/before
python3 ui-ux-master/scripts/audit.py audit/after.html --widths 390 --height 560 --out build/after
python3 ui-ux-master/scripts/audit.py audit/after.html --widths 390 --height 560 --out build/change --baseline build/before
python3 ui-ux-master/scripts/audit.py audit/after.html --widths 390 --height 560 --out build/repeat --baseline build/after
```

A pixel changes if any RGB channel exceeds the allowed delta. The default is zero. Keep the rendering environment fixed. Review the baseline first. A new original design needs a brief and visual judgment. Pixel comparison helps keep a design stable after approval.

## When the background moves

[The sky test](sky.py) briefly hides foreground text while preserving its layout. It uses the actual text ranges and foreground color to measure contrast against rendered pixels beneath the cabin description during night, dawn and dusk. Run `python3 audit/sky.py` with Pillow 13 and Playwright Chromium. The assertion requires at least 4.5:1 at each sampled point on three viewport sizes. Sampling can miss an intermediate frame.

Composition, balance and taste still need an eye. The [brief for a fresh judge](../ui-ux-master/references/judge.md) says what to look for.
