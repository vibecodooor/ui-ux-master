# The finish pass

## Inspect the composition first

1. Render with final fonts and real-length content. Start at the intended viewing size. Look away and back. Name the first thing you see, the task, and the next step. If they conflict, change the layout before touching the decoration.
2. Review a thumbnail and a grayscale view. Check the silhouette, relative emphasis, reading order, and whether state depends on hue. Remove duplicate labels, outlines, badges, and explanatory text that repeats the control.
3. At actual size, trace the leading and trailing edges through each group. Check baselines, numeral columns, line endings, wrap points, and gaps before and after each section. Inspect the visible ink as well as the box. A triangle can need a slight optical offset inside a centered hit area.
4. Enlarge a screenshot to inspect seams, inconsistent stroke weights, halos, cropped shadows, icon padding, and edge artifacts. Check thin rules at 1× and 2× when relevant. Retain fractional layout values where they improve alignment. Return to actual size before deciding.
5. Exercise the hardest state. Long titles, validation errors, a narrow sheet with the keyboard open, or a changing number often expose a problem that the default state hides. Fix the rule responsible and rerender both affected and neighboring cases.

## Run the pixel audit

From the skill folder, use Python 3 with Playwright, Chromium and Pillow installed. Run on a trusted local page or an authorized URL. The audit opens a clean browser context and saves local screenshots and JSON. Keep sensitive screens private.

```sh
python3 scripts/audit.py assets/camera.html --out checks/first --widths 390,800,1280 --states
python3 scripts/audit.py assets/camera.html --out checks/next --widths 390,800,1280 --baseline checks/first
```

Inspect the images before approving a baseline. Use the same engine, OS, fonts, scale, data and animation phase. A default run uses reduced motion. Run again with --motion for the real entrance and separately interact with the hardest state. Compare only settled or explicitly synchronized scenes. Use --scale 2 for high density. A pixel delta is a regression signal against your own approved design. Never require a reference image for original work.

Declare `--spacing-scale` and `--type-scale` on :root and the audit reports every authored length that misses them, with the selector and the value. It reads rules from the page, its media and container queries, and style attributes. Fluid functions, em and calc results are outside the check. Serve the page over HTTP when it links a stylesheet. The report always lists the lengths in use under `authored`, which shows where an older screen drifted. Add --spacing to save each view with its padding, gaps and margins drawn on top. Blue values are on the scale. Coral values fall between steps, usually from a percentage or a fluid function. Decide whether each one is deliberate.

--states operates every radio, tab, switch, checkbox, pressed button and slider, then measures again. It reports words whose size, weight or tracking changes, a control that moves away from the pointer, and every new finding in that state. It never presses a plain button or a link. Run it where a choice can do no harm, such as a local page with sample data. When a change of type is deliberate, add `data-live-type` to that text and say why. It can't read words that are drawn in a canvas or a picture. Take a screenshot of every choice at phone and desktop width and compare the height and the strokes of those letters yourself.

Treat nonzero deltas as review items. Look at the highlighted regions and distinguish an intentional change from a broken layout. Never overwrite the accepted baseline to silence a finding. Review visual weight and optical centering manually. Computed contrast covers opaque solid backgrounds. For text over a photo, gradient or canvas, add `data-over-art` and the audit compares each text with the pixels behind it. It lists every reading under `overArt`. Repeat at the brightest and darkest moment of a moving scene. Scroll to both ends of a page with a fixed bar and confirm that every control comes clear of it. Verify focus visibility by tabbing in both directions. Check equal spacing and baselines only where the design declares them.

## Choose a test matrix

| Surface | Critical checks |
| --- | --- |
| Web | 320, 390, 768, and 1440 CSS px where applicable. Check each changed threshold one pixel to either side. Try short landscape, 200% zoom, long content, keyboard navigation, and reduced motion. |
| Touch or Duo | Aim for 44 × 44 CSS px on touch web, 44 pt on iOS, and 48 dp on Android. Confirm safe areas, input visibility, and preservation of the active task through resizing. |
| Data or poster | Inspect exact export dimensions, thumbnail readability, final crop, title clearance, units, labels, and font loading. Compare values to the supplied data. |
| All | Measure actual foreground and background pairs including selected and error states. Target 4.5:1 for normal text and 3:1 for large text and meaningful control boundaries. Check focus against its surroundings. |

Use [inspect.js](../scripts/inspect.js) as a read-only browser expression in an approved test environment. It returns viewport and geometry findings without copying page text. For Playwright Python, pass the script contents to `page.evaluate`. The built-in 44 px target flags candidates for touch review. Inspect inline links and intentional scrolling in context. To check a shared edge, give the elements the same `data-rail` value on a test fixture. It checks left edges within half a CSS pixel. Use a distinct name per pane.

Use `data-rail-end` for right edges. Use `data-baseline` on untransformed single lines with explicit line height for an approximate font-metric comparison. Add `data-gap` to an unwrapped row or column of at least three items with intended equal spacing. Add `data-boundary` to buttons whose solid border or fill must distinguish them from the surrounding surface. It samples the top edge against the parent background at 3:1. Add `data-over-art` where text crosses a canvas, SVG or photo. A headline that the artwork draws itself stays transparent in CSS and is left out, so check that one by eye.

Without --states the probe covers the current document at the current state. Inspect frame contents separately. Check overlays, painted bounds, contrast, native semantics, focus, motion, and perceived weight directly. A scrollbar, a missing resource, or a control obscured by a sticky footer needs a real fix. Avoid hiding overflow to silence a check.

Record the tested size, state, observation, correction, and outcome. For example, “At 320 px, the footer covered the last input. Added space for the dock and confirmed the input stays visible on focus.” Identify any untouched runtime or device. Keep private captures local.
