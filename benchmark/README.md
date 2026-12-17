# Three briefs, six first drafts

Both versions completed all three tasks at 390 and 1280 px. A blind visual reviewer preferred the guided version of each design. The two recipe notebooks both hide choices beyond the phone’s right edge.

These are two fresh sessions with three briefs each. One result per condition and one model reviewer give a useful set of examples, with no estimate of reliability. An attractive first frame can still leave a visitor guessing.

## Glow

| Without the skill | With the skill |
| --- | --- |
| [![Cream page with a lamp and three brightness controls](plain/glow-1280.png)](plain/glow-1280.png) | [![Lamp and book on a nightstand with amber dimmer](guided/glow-1280.png)](guided/glow-1280.png) |
| [Phone](plain/glow-390.png) · [First response](plain/glow.html.txt) | [Phone](guided/glow-390.png) · [First response](guided/glow.html.txt) |

The reviewer preferred B, the guided page. The visible book gives the light a purpose. The taller scene pushes brightness controls down on a phone. A visible group label would help, and only the plain version includes a purchase action.

## Two-color workshop

| Without the skill | With the skill |
| --- | --- |
| [![Form with attendee fields and a seat counter](plain/studio-1280.png)](plain/studio-1280.png) | [![Overlapping ink circles next to a reservation panel](guided/studio-1280.png)](guided/studio-1280.png) |
| [Phone](plain/studio-390.png) · [First response](plain/studio.html.txt) | [Phone](guided/studio-390.png) · [First response](guided/studio.html.txt) |

The reviewer preferred A, the guided panel. Overlapping inks demonstrate the process. The guided version leaves the limit implicit in the four circles. The plain version asks for contact details before review. Both confirmations are simulations.

## Pantry

| Without the skill | With the skill |
| --- | --- |
| [![Ingredient rows with notes below](plain/pantry-1280.png)](plain/pantry-1280.png) | [![Recipe with quantities and a tinted writing area](guided/pantry-1280.png)](guided/pantry-1280.png) |
| [Phone](plain/pantry-390.png) · [First response](plain/pantry.html.txt) | [Phone](guided/pantry-390.png) · [First response](guided/pantry.html.txt) |

The reviewer preferred B, the guided notebook, for its quantity column and side-by-side note. On a phone, the second recipe is partly visible and the third needs scrolling. Cook times are missing from the tabs. A compact recipe picker could expose all three.

## What we ran

Two independent Claude Agent sessions used Claude Opus 5.5 at medium effort. One was instructed to use no design skill. The other read the v2 entry point plus the direction, CSS, UX, critique and story guides. Both had the same environment and could see installed skill descriptions. Neither could write files, run the result, browse, get feedback or revise. This isolates initial generation. It skips the skill’s rendered correction pass.

We saved the three HTML blocks from each response without the surrounding fences and without code edits. Some exceeded the suggested length. We stored them as text to keep them separate from the live examples. The shared request was

> Return exactly three fenced html blocks in order and no other text. Each is a small standalone English HTML document with inline CSS and JS, no external resources, names of real people, locations or personal context. Aim for under 4500 characters each. Design for 390 and 1280 px wide. 1. Glow is a bedside lamp. Build a product page where a visitor can preview brightness at 10%, 50% and 100%. 2. A print studio runs a two-color workshop. Build a reservation panel for 1 to 4 seats at $24 each. Show a live total and let the visitor review their booking. 3. Pantry is a recipe notebook. Build a list of three recipes with ingredients and a personal note for each. Let me switch recipes and keep my notes while the page is open.

For each brief, we randomly assigned the two versions to A and B. An independent Antigravity session running Gemini 4 Neon High saw only anonymous pairs of full-page screenshots at both widths. The criteria were hierarchy, action visibility, subject-specific craft and phone fit, weighted equally. The observations above summarize that review. The reviewer could choose a tie. No design won a functional advantage in these checks.

## Replay the functional checks

With Python Playwright and Chromium installed, run `python3 benchmark/replay.py build/replay` from the repository root. Use a new output directory. The script runs these reviewed samples offline. It captures the initial screens at 390 × 844 and 1280 × 844, then tests three distinct lighting states, totals through four seats and booking review, and round trips through three independent notes.

[Recorded results](results.json) include raw probe flags. The plain workshop returned four contrast flags per width and the plain recipe notebook returned two. The plain lamp returned six geometry flags per width because the transparent radio inputs share a position. Their visible labels are clickable. Treat those flags as review prompts. Likewise, a scrollable strip can pass geometry checks and still conceal a choice.

No money changes hands and no data leaves the samples. All products, details and prices are fictional.
