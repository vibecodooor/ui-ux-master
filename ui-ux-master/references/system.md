# A system that serves the subject

## Establish the composition

Start in grayscale with final-length text. Mark the first fixation, the next reading edge, and the action or conclusion. Use a blurred or thumbnail view to check visual weight. If four rectangles compete, remove boundaries and regroup content before changing colors.

For a new product, make a small decision sheet. Record the display and reading typefaces, two key alignments, spacing rhythm, accent purpose, image treatment, and motion trigger. For existing work, derive those decisions from the best working screen. Preserve intentional irregularities such as hanging punctuation.

| Direction | Structure | Detail worth keeping | Where it fails |
| --- | --- | --- | --- |
| High-frequency work | Repeated rows on stable columns, a quiet neutral ground, one accent | Actions stay in place across success, retry, and undo | Hero type and decorative motion slow scanning |
| Live scene | One lit object or place behind quiet text | The visitor moves it and it answers a real question | Art behind small text, motion that never rests |
| Ink and paper | A sheet seen from an angle, few large shapes, solid ink buttons | Two inks make a third where they overlap | Every panel raised, so everything looks clickable |
| Specimen | One object in a jeweller's light, a light title, small exact labels | The same object, turned the same way, marks its row in the list | Fine detail disappears in small thumbnails |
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

When light, material or space is part of the product, continue with [real light and material](light.md). For something printed or made by hand, see [ink and paper](print.md).

For a scene behind text, reserve clear space behind the words at every width. Choose one meaningful entrance, make it interruptible, and render the final pose under reduced motion. Reserve gestures for objects with a meaningful change. Provide a button or a range input for every drag.

## Make reusable components

For each component, specify what may change and what stays stable. A queue row has identity, quantity, status, and an action. Labels may wrap. Columns share widths. A status change preserves row position unless a filter excludes it. The next focus target is defined before removal.

Use native semantics and a state cue beyond hue. Keep validation text next to its input, reserve room for changing labels, and separate decorative icon size from hit area. If the project supports themes, map roles per theme and inspect the same states on both.

The examples need no external skill, library, API or remote font.
