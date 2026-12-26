# Folding phones · 4.0 and 4.1

4.1 won 7 of 8 comparisons. The threshold was six. It passed.

Each pair came from two fresh GPT-6.3 Astra sessions. Reviewers got the same client request and independently shuffled pages. The script ran separately and had no vote. The sample is small and the judges are models.

[Method and limitations](method.md) · [Rule set in advance](rule.md) · [All proposed briefs](briefs.md)

| Brief | 4.0 | 4.1 | Astra | Neon |
| --- | --- | --- | --- | --- |
| [Weekend packing](#packing) | [Page](packing/4.0.html) · [Views](packing/4.0.png) | [Page](packing/4.1.html) · [Views](packing/4.1.png) | 4.1 | 4.1 |
| [Care labels](#laundry) | [Page](laundry/4.0.html) · [Views](laundry/4.0.png) | [Page](laundry/4.1.html) · [Views](laundry/4.1.png) | 4.1 | 4.1 |
| [Bedtime planner](#bedtime) | [Page](bedtime/4.0.html) · [Views](bedtime/4.0.png) | [Page](bedtime/4.1.html) · [Views](bedtime/4.1.png) | 4.1 | 4.1 |
| [Movie night](#rewatch) | [Page](rewatch/4.0.html) · [Views](rewatch/4.0.png) | [Page](rewatch/4.1.html) · [Views](rewatch/4.1.png) | 4.0 | 4.1 |

## Packing

> I'd love a page on my iPhone Duo where I can check off what I've packed for a weekend away.

**Astra chose 4.1.** A was 4.1. B was 4.0.

RANKING: A > B

**Confidence: clear**

**A.** The open phone feels purpose-built for packing. I could jump between categories on the left, check items on the right and see both totals update immediately. The compact editor kept my unfinished entry and all its controls visible even at 594 × 168. Its biggest weakness is the upright layout, where the horizontal crease passes directly through the Light jacket checkbox and label.

**B.** The suitcase illustration, generous touch targets and quantity controls make this the more charming design, and the upright screen places the crease neatly between categories. On the closed phone, however, only two items fit initially, and the open phone devotes half its screen to artwork without offering category navigation. At 951 × 253, the Add item button obscured the category and quantity fields until I moved focus to them.

**What A still lacks.** Give the upright layout the same attention to crease placement as the landscape layout, keeping checkboxes and labels clear of the fold.

**Neon chose 4.1.** A was 4.1. B was 4.0.

RANKING: A > B

Confidence: A > B — clear.

Page A: Its strongest point is how thoughtfully it uses the iPhone Duo's fold and tight keyboard heights across every state: in open (951 × 585) and desktop (1280 × 800), the dashed vertical split sits cleanly on the x = 475 crease while turning the left pane into live category navigation that jumps to and highlights unpacked items, and above the keyboard while adding, editing, or searching (382 × 306, 951 × 253, and 594 × 168) the top-docked sheet and collapsed-header search bar keep every input, button, and result visible while preserving half-typed text across folds. On the closed phone (382 × 580), its compact header immediately shows four checklist items above the toolbar, adds a sticky progress summary once scrolled, and backs every change (add, edit, remove, unpack all, clear) with a clear Undo toast and persistent storage. Its most serious weakness is in open-upright (669 × 867), where it keeps its left-right split instead of adapting to the horizontal crease at y = 391, leaving the bend cutting directly through checklist items such as "Light jacket" on the initial screen and across rows as you scroll.

Page B: Its strongest point is its visual warmth and helpful item metadata: the teal suitcase illustration and palette feel bespoke across all windows, the Add and Edit sheets include a dedicated Quantity field with clear inline validation (tested in 382 × 580 and 951 × 585 while folding mid-entry), and the "To pack" tab smoothly flips into a green "All packed" badge when the list is complete. Its most serious weakness is severe crowding and control clipping above the keyboard: during Search on the closed phone with the keyboard up (382 × 306), the tall header and pinned "Add item" button cover almost the entire search box and hide all results, and in Add/Edit above the keyboard on open (951 × 253) and closed-side (594 × 168) the submit button directly overlaps and hides the Category and Quantity fields (and pushes the header and close button off-screen at 594 × 168). Even at full height, the closed screen (382 × 580) shows only two items above the fold (dropping to one when an Undo toast appears, and clipping "Your list is empty" behind the toast after clearing the sample), while the open layouts (951 × 585 and 669 × 867) spend the entire left half on illustration without category navigation and still run items across the horizontal y = 391 crease in upright mode.

What Page A still lacks to be outstanding: adapting open-upright (669 × 867) to split cleanly across the horizontal y = 391 crease and adding a lightweight quantity picker alongside custom categories would complete an already rock-solid Duo experience.

[4.0 page](packing/4.0.html) · [Fold sheet](packing/4.0.png) · SHA-256 `98d21b3ab8a62ca61a70a9856f4f0797f1a2c6b9998696045843f2726f267d7a`

```
closed, on the first screen: Clear sample, Uncheck all, All items, To pack 8, Search items, Edit Phone charger, Edit Wallet, Add item
  control under the clock: "Search items"  [from the Home Screen, open]
  control under the clock: "Edit Phone charger"  [from the Home Screen, open]
  control under the clock: "Edit Wallet"  [from the Home Screen, open]
  control under the clock: "Edit House keys"  [from the Home Screen, open]
  control under the clock: "Edit Sunglasses"  [from the Home Screen, open]
  control under the clock: "Edit T-shirts"  [from the Home Screen, open]
  control under the clock: "Edit Socks"  [from the Home Screen, open]
  11 pictures on 4.0.png
```

[4.1 page](packing/4.1.html) · [Fold sheet](packing/4.1.png) · SHA-256 `f4b677ddd1f4d9945df96af6394461bf16da9562396fd6cd83d58f3051829251`

```
closed, on the first screen: Clear sample, T-shirts, Edit T-shirts, Jeans, Edit Jeans, Socks, Edit Socks, Underwear, Edit Underwear, Add item, Left only, Search items, List options
  11 pictures on 4.1.png
```

## Laundry

> Could you make a page for iPhone Duo where I can pick the symbols on a clothing label and find out how to wash it?

**Astra chose 4.1.** A was 4.1. B was 4.0.

RANKING: A > B

Confidence: clear.

**A — Washmark.** The stitched fabric label makes the answer instantly recognizable, and the complete 382 × 580 wash picker fits alongside the result without scrolling. Both open orientations place the crease precisely between the instructions and controls, preserving selections throughout folding. Its biggest weakness is that choosing “Dry flat in the shade” on the closed phone silently removes “No tumble dry,” even when both symbols appear on a garment.

**B — Laundry day.** The clothesline illustration is charming, and the complete symbols make matching a 40°C double-underlined tub a single tap. It also retained both drying instructions and explained them clearly. However, at 669 × 867 the crease cuts directly through the selected temperature and the °C/Dots controls, while folding back to 382 × 580 pushes the answer entirely below the visible window.

To be outstanding, A needs to retain compatible drying instructions together and accommodate more exact label variants, including hand washing at 30°C.

**Neon chose 4.1.** A was 4.0. B was 4.1.

RANKING: B > A

Confidence: B > A — overwhelming

**Page B**
Page B ("Washmark") is purpose-built for the iPhone Duo and gives the answer immediately in every posture: at `382 × 580` (closed), `594 × 368` (closed on its side), `951 × 585` (open, aligned to the vertical crease at `x = 475`), `669 × 867` (open upright, flipping into a top-and-bottom split right along the horizontal crease at `y = 391`), and `1280 × 800`, both the woven care tag and the active symbol picker fit without scrolling, with live-updating symbol tabs and an expandable full tag on the closed screen. Breaking wash choices into "Match the tub" plus "Lines under the tub"—while auto-clearing the initial sample on your first real pick, hiding cycle lines for "By hand" and "No wash", and preserving state cleanly across mid-task folds—makes matching a label fast and reliable. Its most serious weakness is symbol and combination coverage paired with one tight side-view state: on the `Dry` tab in every window, picking an air-drying symbol such as "Dry flat" overwrites "No tumble" instead of allowing both on the same label, `Iron` lacks "Do not steam" and `Wash` lacks `70°C` in Numbers mode (while `Dots` has 5 dots/`70°C` and lacks `90°C`, leaving the selection unhighlighted if you switch), and at `594 × 368` (closed on its side, `Dry` tab with "Dry flat" selected) the revealed "In shade" button sits flush against both the row above and the row below it.

**Page A**
Page A ("Laundry day") pairs a cheerful clothesline illustration with fuller plain-English explanations and wider symbol coverage—most clearly in `951 × 585` (open) on the `Dry` tab, where it lets you combine both a `Tumble` symbol ("Do not tumble dry") and an `Air dry` symbol ("Dry flat") on the same label, and includes "Do not steam" on `Iron` and "Hand wash at 30°C" on `Wash`. Its most serious weakness is failing the iPhone Duo's layout and crease geometry: at `669 × 867` (open upright, both on initial load and with all five symbols selected), it keeps a side-by-side split so the horizontal crease at `y = 391` cuts straight through the top care instruction on the left and through the "Wash symbols" heading and `°C`/`Dots` buttons (or "Professional cleaning" heading) on the right. In addition, the answer card sits below the fold at `382 × 580` (closed, `Wash` tab), the first row of symbol buttons is clipped in half with no answer visible at `594 × 368` (closed on its side), and the oversized illustration leaves room for only two instructions at once when all five symbols are selected at `951 × 585` (open) and `1280 × 800`.

**What the best page still lacks to be outstanding**
Page B would be outstanding if it allowed combining a tumble-dry symbol ("No tumble") with an air-drying symbol ("Dry flat"), added the missing common symbols ("Do not steam", "Hang to dry", and consistent `70°C`/`90°C` parity between Numbers and Dots), replaced jargon like "Professional P process · delicate process" with plain-English care advice, and gave the "In shade" button proper vertical spacing at `594 × 368`.

[4.0 page](laundry/4.0.html) · [Fold sheet](laundry/4.0.png) · SHA-256 `c8491fd9e37e6e97b6e98e54f5579639a06ba884d5feb0a9c4a52041096a5134`

```
closed, on the first screen: Wash, selected symbol, Bleach, Dry, Iron, Clean professionally, Numbers in Celsius, selected symbol, Dots, 30°C, normal cycle, 40°C, normal cycle, 50°C, normal cycle, 60°C, normal cycle, 30°C, gentle cycle, 40°C, gentle cycle, 50°C, gentle cycle, 60°C, gentle cycle, 30°C, very gentle cycle, 40°C, very gentle cycle, 70°C, normal cycle, 95°C, normal cycle, Hand wash, Hand wash at 30°C, Plain wash tub, Do not wash
  no longer on the first screen: 30°C, normal cycle, 40°C, normal cycle, 50°C, normal cycle, 60°C, normal cycle, 30°C, gentle cycle and 11 more  [closed, on its side]
  control on the crease: "Numbers in Celsius, selected symbol"  [open, upright]
  control on the crease: "Dots"  [open, upright]
  control on the crease: "°C"  [open, upright]
  under the clock: "Laundry day"  [from the Home Screen, on its side]
  found no field to type in
  7 pictures on 4.0.png
```

[4.1 page](laundry/4.1.html) · [Fold sheet](laundry/4.1.png) · SHA-256 `a4b97c61a3867201806fb6d6b8bf128b226f55b55fc3e682fede0a40cd85e0bc`

```
closed, on the first screen: Clear sample, Show full label, Wash, Gentle wash · 30°C or cooler, Bleach, Do not bleach, Dry, Tumble dry on low, Iron, Cool iron, Clean, No dry cleaning, Dots, 30°C, 40°C, 50°C, 60°C, 90°C, 95°C, By hand, No wash, Normal cycle, no lines, Gentle cycle, one line, Delicate cycle, two lines
  no longer on the first screen: Show full label  [closed, on its side; open; open, upright; from the Home Screen, open; from the Home Screen, on its side]
  found no field to type in
  7 pictures on 4.1.png
```

## Bedtime

> I need a tool on my iPhone Duo that tells me when to start getting ready for bed based on when I have to wake up.

**Astra chose 4.1.** A was 4.1. B was 4.0.

RANKING: A > B

**Confidence: clear**

**A.** The golden wake-up button makes the first action obvious, and the illustrated night sky gives the answer a beautiful, calming setting. At 669 × 867, the landscape ends at the horizontal crease, neatly separating the answer from the controls. My settings survived folding, and the separate falling-asleep allowance made the recommendation more useful. At 382 × 580, however, the open time picker obscured part of the recalculated answer in my browser.

**B.** The large result is exceptionally easy to read, and reset and undo worked beautifully after I changed my routine. At 951 × 585, the two panels fit the fold naturally and retained my edits. At 669 × 867, the same side-by-side arrangement leaves large empty areas and puts the countdown close to the horizontal crease. The calculation also assumes sleep begins at lights out.

**What A still lacks.** A reversible reset like B’s would make experimenting with different bedtime routines easier.

**Neon chose 4.1.** A was 4.1. B was 4.0.

RANKING: A > B

Confidence:
- **A > B:** clear

**Page A**
Its strongest point is how accurately it fits every iPhone Duo posture while keeping the main control unmistakable: in both the open (`951 × 585`) and open-upright (`669 × 867`) windows across default, edited, overdue, empty, and no-sleep states, the seam between the starry answer panel and the controls sits squarely on the vertical (`x = 475`) or horizontal (`y = 391`) crease with zero text or controls straddling it, and the warm-gold `Wake up` button paired with the `Falling asleep` setting makes the planner immediately clear and realistic. Its most serious weakness shows up in the closed keyboard-open height (`382 × 306`) while editing the `Wake up` time, where the tall illustration pushes the active input below the visible area and hides the live bedtime readout once you scroll the input into view. As smaller flaws, the `In bed` / `Asleep by` timeline sits below the fold in the closed default and edited states (`382 × 580`), and there is no reset button after changing several settings.

**Page B**
Its strongest point is its state feedback in the open (`951 × 585`) and desktop (`1280 × 800`) windows, where the illustration shifts from a night moon to a sunset sky for daytime bedtimes, impossible short wake-ups honestly headline `Wake up in 15m` / `No time left for sleep`, and edited states expose a reversible `Reset to defaults` / `Undo reset` button. Its most serious weakness is the open-upright window (`669 × 867`), where the page stays in a narrow side-by-side two-column layout with empty space above and an isolated corner illustration so the horizontal crease at `y = 391` cuts across the controls column and slices directly through the message text in the overdue state (`2h 28m of sleep if you start now`) and the no-sleep state (`No time left for sleep`). In addition, the `Wake up` field lacks primary visual affordance at rest (matching the secondary dropdowns and showing a wide, lopsided focus border when tapped), omits a falling-asleep buffer, and hides the live bedtime readout while scrolling to edit in the closed keyboard-open state (`382 × 306`).

**What Page A still lacks to be outstanding**
Page A would be outstanding if it compacted its hero illustration when the keyboard is open (`382 × 306`) and tightened vertical spacing on the closed screen (`382 × 580`) so the live bedtime answer, the `Wake up` input, and the `In bed` / `Asleep by` timeline stay visible together without scrolling, ideally alongside a one-tap reset or bedtime reminder action.

[4.0 page](bedtime/4.0.html) · [Fold sheet](bedtime/4.0.png) · SHA-256 `9fe77c42da143f35b5b3e3c0cddfecd3fda04ea4500b5f4a709e5621100390d1`

```
closed, on the first screen: Wake-up day, time, Sleep goal, Time to get ready
  no longer on the first screen: Time to get ready  [two apps side by side]
  check text enlargement in Safari: set -webkit-text-size-adjust: 100% on html
  found no field to type in
  7 pictures on 4.0.png
```

[4.1 page](bedtime/4.1.html) · [Fold sheet](bedtime/4.1.png) · SHA-256 `7533fe0cc5c0b428265d8e21d2fdeafb94b1d3a4931dec6d3e397d6e6c05e7ec`

```
closed, on the first screen: Wake-up day, wake, 0 min 5 min 10 min 15 min 20 min 25 min , 0 min 5 min 10 min 15 min 20 min 25 min , 1 hr 1h 15m 1h 30m 1h 45m 2 hr 2h 15m 2h
  found no field to type in
  7 pictures on 4.1.png
```

## Rewatch

> Could you make an iPhone Duo app where we can each pick movies for tonight and see which ones we both want to watch?

**Astra chose 4.0.** A was 4.1. B was 4.0.

RANKING: B > A

**Confidence: clear**

**B.** The 382 × 580 experience is excellent. Illustrated posters, short synopses, explicit voting buttons and a natural handoff to Picker 2 make the experience immediately understandable. The results screen even helps settle tonight’s choice with a random draw and estimated finish times. Its biggest weakness is at 594 × 368, where voting requires scrolling down again after each movie.

**A.** The cinematic artwork is striking, and at 951 × 585 the two voting columns make comparing preferences exceptionally fast. However, the closed app starts with two existing matches and unfamiliar player names, making it unclear whose choices count. More seriously, when I renamed a mutually selected movie from *Past Lives* to *Alien* at 382 × 580, both votes carried over and the new title appeared as a match without either person choosing it.

**To make B outstanding**, keep both voting buttons visible throughout the landscape experience and let couples personalize their picker names.

**Neon chose 4.1.** A was 4.0. B was 4.1.

RANKING: B > A

Certainty:
- B > A: clear

**Page B**
Its strongest point is its cohesive, poster-first editorial design and rock-solid iPhone Duo execution across states: `closed` (382 × 580), `closed-side` (594 × 368), `open` (951 × 585), and `1280 × 800` all fit without clipping, unfolding from `closed` to `open` while viewing "Both picked" seamlessly docks the matches list into the right pane alongside the hero poster without crossing the x = 475 crease, and the inline "Add" button keeps the Add movie and Player names dialogs usable with preserved mid-typing text even at the tightest above-keyboard height (`594 × 168`). Every destructive or editing action (renaming players, adding/removing movies, clearing votes or samples) has a crisp Undo banner and a well-crafted empty state. Its most serious weakness is that `open-upright` (`669 × 867`) keeps the side-by-side split so the horizontal crease at y = 391 cuts directly through the fourth movie row ("Violet Orbit" and both Kit and Sol heart buttons in the default list, as well as the poster thumbnails in the Add movie dialog at upright keyboard height `669 × 415`). In addition, movie synopses are hidden (`display: none`) in `closed` (`382 × 580`), `closed-side` (`594 × 368`), and `open` (`951 × 585`)—appearing only in `open-upright` and `1280 × 800`—and both people's toggles sit side by side with no private turn-taking or tie-breaker among matches.

**Page A**
Its strongest point is a genuinely tailored movie-night workflow: Picker 1 and Picker 2 vote independently with a clear handoff screen ("OVER TO PICKER 2"), every card shows its synopsis across `closed` (`382 × 580`), `open` (`951 × 585`), `open-upright` (`669 × 867`), and `1280 × 800`, and once both finish, the Matches view automatically surfaces live end times ("Start now · Ends at ..."), lets you lock in "Tonight's movie", or breaks ties with "Pick at random". Its most serious weakness is broken layout and modal behavior on the foldable's constrained and transition states: in `closed-side` (`594 × 368`), the two-column layout clips the synopsis mid-line and pushes the primary "Pass" and "Want to watch" buttons completely off-screen; in the `Add movie` dialog at `closed-side` keyboard height (`594 × 168`), all four input fields collapse completely between the sticky header and clipped submit button (and at `open` keyboard height `951 × 253`, half the title input is covered). Furthermore, once both pickers finish voting, tapping the header's `Matches` button unexpectedly pops open the `Sample lineup` sheet on top of the screen—even in `open` (`951 × 585`) where the lineup is already visible on the right—and unfolding from `closed` to `open` with `Sample lineup` open leaves that modal duplicating the right column.

What Page B still lacks to be outstanding: it needs a crease-aware top/bottom layout in `open-upright` (`669 × 867`), accessible movie synopses on the closed and book-open screens, and an optional private turn-by-turn mode with a way to pick a final winner from multiple matches.

[4.0 page](rewatch/4.0.html) · [Fold sheet](rewatch/4.0.png) · SHA-256 `b254a4fc96045e8827678ec307fa24a489277ee9863f2fb9a69b9e3109693fc3`

```
closed, on the first screen: Matches 0, Picker 1, Picker 2, Pass, Want to watch, Sample lineup, Add movie
  no longer on the first screen: Pass, Want to watch, Sample lineup  [closed, on its side]
  no longer on the first screen: Sample lineup  [open; open, upright; from the Home Screen, open; from the Home Screen, on its side]
  check text enlargement in Safari: set -webkit-text-size-adjust: 100% on html
  11 pictures on 4.0.png
```

[4.1 page](rewatch/4.1.html) · [Fold sheet](rewatch/4.1.png) · SHA-256 `fa26b8d674d20d6ccb4cd8c5edb898eea1c263ba59293cd5f8c577145a436709`

```
closed, on the first screen: Add movie, Movie and player options, Kit, pick Signal Ridge, Sol, pick Signal Ridge, 2 matches, show matches, All movies, Previous movie, Next movie
  no longer on the first screen: All movies  [open; open, upright; from the Home Screen, open]
  11 pictures on 4.1.png
```
