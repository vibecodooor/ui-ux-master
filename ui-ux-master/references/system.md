# A system that serves the subject

## Establish the composition

Start in grayscale with final-length text. Mark the first fixation, the next reading edge, and the action or conclusion. Use a blurred or thumbnail view to check visual weight. If four rectangles compete, remove boundaries and regroup content before changing colors.

For a new product, make a small decision sheet. Record the display and reading typefaces, two key alignments, spacing rhythm, accent purpose, image treatment, and motion trigger. For existing work, derive those decisions from the best working screen. Preserve intentional irregularities such as hanging punctuation.

| Direction | Structure | Detail worth keeping | Where it fails |
| --- | --- | --- | --- |
| High-frequency work | Repeated rows on stable columns, a quiet neutral ground, one accent | Actions stay in place across success, retry, and undo | Hero type and decorative motion slow scanning |
| Illustrated story | Layered scenery at the margins, one object nearest the action | Reuse that object in a working result or transition | Busy art behind the headline, empty device shells |
| Warm print | Cream ground, flat pastel field, dark edges, deep green action | Pressed depth decreases as the button moves | A stack of raised panels makes everything look clickable |
| Field guide | Botanical silhouette, editorial title, quiet labels, generous paper | Repeat a recognizable detail at list and specimen scale | Fine illustration disappears in small thumbnails |
| Graphic poster | Oversized type and one subject-specific shape | Let text and image interlock with a clear knockout | Type loses a stem or counter on the intersecting shape |

These are starting points. For a new subject, choose its own organizing detail. A music editor can align edits to the beat grid. An invoice tool can align totals to the decimal. A pottery shop can use the scale of a hand to show the size of each vessel.

## Define the small set of rules

Use the [shared CSS](../assets/system.css) as an editable specimen. Load its licensed font alongside [the license](../assets/OFL.txt). In an existing app, translate roles into its theme. Avoid importing global resets into the product.

| Role | Starting value | Tune against |
| --- | --- | --- |
| Paper, ink, muted ink, line | Neutral ground, strong type, secondary ink, low emphasis rule | Readability of small labels and boundaries that carry meaning |
| Action, on-action, focus | A complete foreground and surface pair plus a distinct outline | Rest, hover, pressed, disabled, selected, and surrounding colors |
| Spacing | One declared scale. 4 to 8 px near, 8 to 16 px inside a group, 24 to 32 px between groups, 40 to 96 px between sections. See [layout standards](standards.md) | Optical gaps between actual glyphs, icons, and adjacent groups |
| Type | 16/24 reading, 14/20 secondary, 20/26 section, fluid display. Declare the fixed sizes too | Final font metrics, text scaling, line breaks, and language |
| Edges | One content rail per pane, one trailing rail for numerical decisions | Header, list, chart ticks, inputs, and footer |
| Depth | One raised level plus an overlay where needed | Separate navigation, actions, and content with the least chrome that works |

Choose type by testing the longest title, a short label, a price, and two lines of prose together. Set display tracking by eye at the final size. Check pairs such as “ff”, “ri”, and “Wa”. Relax tracking before reducing weight. Keep numerals tabular for changing or comparable numbers. Align mixed sizes on the baseline. Verify the font has the glyphs and weights the content requires.

For a warm print treatment, try paper #FAF6F0, ink #23150E, blush #F8D5C4, butter #FFD166, and pine #1B4332. Set outlines to 2 px. Give a preview an 8 px hard offset and the main button 3 px. On press, move 2 px and reduce its shadow to 1 px, keeping the outer edge stable. Keep lists flat. Replace these tokens together when the brand changes.

For illustrated storytelling, reserve clear space behind the words at every width. Anchor the trail to the moving object. Keep the text independent. Choose one meaningful entrance, make it interruptible, and render the final pose under reduced motion. Reserve gestures for objects with a meaningful change. Provide a button equivalent for drag.

## Make reusable components

For each component, specify what may change and what stays stable. A queue row has identity, quantity, status, and an action. Labels may wrap. Columns share widths. A status change preserves row position unless a filter excludes it. The next focus target is defined before removal.

Use native semantics and a state cue beyond hue. Keep validation text next to its input, reserve room for changing labels, and separate decorative icon size from hit area. If the project supports themes, map roles per theme and inspect the same states on both.

The examples combine approaches studied in Taste, the Gem motion study, warm neobrutalism, and the mobile, UX, and verification guides. They need no external skill, hook, API, or remote font.
