# Folding phones

People open the phone to see more of what they are already doing, and close it to go on with one hand. So write one more line into `answer.md`: what does opening it add? Closed, the screen has the answer and its action. Open, it adds the next level beside that: the list next to the item, the ingredients next to the step, the route next to the stop. The same screen, only larger, wastes the second half.

Read this together with the guide for the job, [phone](phone.md), [tool](tool.md) or [page](page.md). Wherever the skill says 390 and 1280 px, look at the closed and the open window first.

## The windows

CSS px in Safari, measured in the simulator of iPhone Duo. Don't tie queries to these numbers, but look at every one of them.

| Held | Window | Left above the keyboard |
| --- | --- | --- |
| Closed | 382 × 580 | 306 |
| Closed, on its side | 594 × 368 | 168 |
| Open | 951 × 585 | 253 |
| Open, upright | 669 × 867 | 415 |
| Open, two apps side by side | 385 × 571 | |

Open, the window is as wide as a small laptop and lower than most phones. A layout made for 1280 × 800 loses its main button here, and that is the most common fault. Height decides:

- The answer and its action are in view in every one of these windows, without scrolling. Size large type and pictures with both directions, such as `min(12vw, 18vh)`, and add queries for `max-height`.
- One fixed bar at most. On its side, a header and a bottom bar leave nothing between them. Let the header scroll away and set the answer beside its action.
- Upright, it isn't a stretched phone. Set pairs side by side and keep lines and buttons to a readable width.

## Two pages of a book

- Lay out the open window in two halves that meet in the middle, `grid-template-columns: 50vw minmax(0, 1fr)`, with at least 24 px on both sides of it. Each half does one whole job. Grids get an even number of columns.
- The crease may cross a picture, a color or running text. It may not cross a headline, an amount, a field or the words on a button. Three tabs or five put one of them exactly there.
- Do this for the flat screen already. Half folded, Safari reports the same window and nothing else, so the page can't react. The queries for it, `(horizontal-viewport-segments: 2)` and `env(viewport-segment-width 0 0)`, are still behind a switch. They can add something, but the middle has to be free without them.
- Upright, the crease runs across at about 390 px. Whatever scrolls can cross it. Fixed things can't sit there. Put what people look at above it and what they press below, and the page also works standing half folded on a table.
- The main action stays on the same side and in the same order in every window. Move only what has to move.

## The strip with the clock

In Safari the clock and the camera sit outside the page. Opened from the Home Screen they lie on a strip 84 px wide: on the right, and on the left when the closed phone is turned on its side.

- With `viewport-fit=cover` the page fills the screen and half of its width is the crease. Then pad all four edges with `env(safe-area-inset-…)`, in the outer shell and only once. Colors and pictures run under the strip, words and controls don't.
- Without it, the system keeps the page off the strip, but the crease is no longer in the middle of the page.

## Nothing gets lost

- One set of elements, moved by CSS. The page isn't reloaded, so words, cursor and focus survive by themselves until a script builds the page again. Never render on `resize`, and never keep one version for closed and another for open.
- The window changes more than once while the phone opens. Don't measure once at the start. Drawings follow a `ResizeObserver`.
- An iPhone enlarges text by itself when the window gets wide. In our test 18 px became 28. Set `-webkit-text-size-adjust: 100%` on `html`. Chromium doesn't show this.
- The browser keeps the place in a plain list. When the list moves into its own scrolling half, it doesn't. Remember the item people were looking at, and scroll it back after the change of width.
- What is chosen stays chosen. Open, it is marked in the list and shown beside it. Closed, the person sees what they were working on, with a way back to the list.
- Title, field and its button fit into 250 px of height, because that is what the keyboard leaves on the open phone.

## Look and check

```sh
python3 scripts/fold.py drafts.png a.html b.html c.html
python3 scripts/fold.py fold.png page.html
```

The first puts the drafts on one sheet, closed and open. Use it for step 3 and step 7. The second belongs to step 5. It takes one open page through every window while a sentence is being typed, and lists what was pushed off the first screen, what lies on the crease or under the clock, and what got lost. The red line is the crease. Fix each line or be able to say why it is right.

In the briefs for the judge, replace the two sizes with closed and open, say that the page is resized and not reloaded, and where the crease is. In the handover, say that the folding was simulated.

## Native apps

Not tested with this skill. Follow [Apple's guideline](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo): one layout by size class, compact outside and regular inside. A split view shows one level more when open. The system moves tab bar and toolbar to the side, so give every item a title and a symbol and leave them there. Respect the safe area on all edges. `ArrangementView` holds two parts on either side of the crease, and `ReservedRegion` keeps your own controls off it.
