# Four briefs for a folding phone

We compared the same model with two versions of the skill. All eight pages are first submissions. The four unfinished development pages from interrupted Claude sessions helped us find layout problems and never entered the vote.

## What we fixed before the test

The candidate adds a folding guide and a Chromium check. It asks the designer what extra work the open screen should make possible. The check marks the crease and side insets, follows a reading position and tries to continue an unfinished sentence through a resize.

We froze [4.0](https://github.com/vibecodooor/ui-ux-master/tree/v4.0.0/ui-ux-master) and the 4.1 candidate before requesting fresh briefs. The Git tree IDs for the skill directories were `a4c175f370c961d528b9c4d42c863fe2fd4f4dcc` and `903878ea0957fb8781d2f22e987d5c8bc997bd71`.

## How we chose the briefs

A fresh GPT-6.3 Astra session wrote eight requests from the format alone. All three app subjects had appeared before, so another fresh session supplied four app requests. From the [ordered list](briefs.md) we chose 3, 6, 7 and 12 before starting the builds. We excluded earlier subjects conservatively, including recipes, watering, bills, books, chores, knitting and dogs. The selection reflects our judgment about subject overlap.

## What the builders saw

Each fresh GPT-6.3 Astra session used high reasoning effort, the default service tier and one isolated copy of its assigned skill. It got the client’s sentence and the same constraints. Build one self-contained HTML page in English with fictional content and no network dependencies. Support the named phone closed, open and while folding, plus a desktop at 1280 px. No phone dimensions were in the task. Builders could revise their own work before handing it in. Each worked alone with the skill’s solo review path. Nobody edited the submissions afterwards.

## How we counted

For each brief, one fresh GPT-6.3 Astra session and one fresh Gemini 4 Neon session got independently shuffled copies named A and B. Gemini reported running gemini-4-neon-high. Reviewers got the request, five screenshots per page plus crease and full-page views, the measured geometry and the instruction to use each page themselves. They weighed clarity, subject-specific design, completeness and how well the task survived folding. Each had to choose one page. The preset threshold was six votes out of eight. Four briefs with two model reviewers each give a small sample. Astra also built both sides.

The frozen script ran on both versions separately. Its observations have no vote. A missing control can mean the page already shows its content. A red line through a scrolling row can go unreported because the upright check only flags fixed or sticky elements. The keyboard pictures are crops. A missing text field says nothing about a native time picker.

## What we checked by hand

We opened all eight HTML files in Safari in the iPhone Duo simulator running iOS 27.3. We closed and reopened the device with each page loaded. We also checked Washmark and the 4.1 movie picker half open. We did not test physical hardware. The Safari checks are separate from the blind Chromium reviews.

- **Packing.** On both pages we typed part of an item, placed the cursor inside it and resized four times in Chromium. Both kept focus, text and cursor. Both reviewers still saw a checklist row on the upright crease in 4.1.
- **Care labels.** In 4.1, choosing Dry flat cleared No tumble. Both reviewers spotted this. The output shows why passing a layout check cannot establish that the combination is correct.
- **Bedtime.** The 4.1 result remained visible above the time picker in our closed Safari simulator. In 4.0 the picker covered the time. The reviewers saw different behavior in Chromium. The exact browser and picker matter.
- **Movie night.** Renaming the preselected Signal Ridge to Painted Dawn in 4.1 kept both votes and listed the new title as a match. Keeping votes makes sense for correcting a spelling mistake. Replacing a film needs a distinct action.

The embedded fonts are covered by the [SIL Open Font License](../../ui-ux-master/assets/fonts/OFL.txt). Test pages use local storage. Use a fresh browser context for each side.
