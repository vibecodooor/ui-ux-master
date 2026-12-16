# Posts and graphics

## Translate a visual identity

Carry over the subject, signature shape, type relationship, and color roles. Recompose for each medium. A control on the app becomes a result on the site and a takeaway in the feed.

The [hike screen](../assets/app.html) condenses a route into one silhouette. The [landscape graphic](../assets/chart.html) expands it into a labeled profile. Both use the same sample distances and elevations. For a real dataset, derive the line, extrema, annotations, and summary from the same input. Identify the source, period, units, and any missing values. Use a zero baseline for magnitude bars. Label a cropped scale explicitly where it affects interpretation.

## Compose a social post

Decide the point of the post before choosing its canvas. Start with the requested platform dimensions. Common starting canvases include 1080 × 1350 for a portrait, 1080 × 1080 for a square, and 1600 × 900 for landscape. Check the actual target crop. Keep essential type outside any overlay and within the safe region. For a 4:5 portrait adapted to a centered square, 135 px at each end fall outside the crop. Reposition the date and venue before delivering a square variant.

In [After Hours](../assets/post.html), record grooves identify a vinyl night without a photo. The counters and stems remain clear because the lower word cuts through the record with a paper-colored outline. Read the artwork at 320 px wide. If the title survives but the date disappears, simplify the footer or enlarge its type.

For a carousel, establish one consistent edge, one idea per frame, and one progression. Check the cover alone, two adjacent frames, and the final action. Supply the actual post copy and useful alt text when requested. An example caption for the poster is “Bring a record you love. The first side starts at 8 PM on June 12. Entry is free.”

## Export

Keep text, artwork, and chart values editable. Load the final font before capturing. For these HTML examples, set the viewport to the exact canvas, use device scale 1, and capture the top-level SVG. Inspect the PNG at 100% and feed size. Verify pixel dimensions, type, alpha, color profile, crop, and spelling. Strip personal metadata. Include an accessible text equivalent for factual visuals.

[Export helper](../scripts/export.py) requires a local Python Playwright installation with Chromium. From the skill directory, run `python3 scripts/export.py /path/to/empty-output`. It exports the two bundled examples without contacting a service. Adapt the canvas and reflow the composition together.
