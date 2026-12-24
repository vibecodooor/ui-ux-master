# Three briefs, with and without the skill

Each session of the same model got one brief. Three could use the skill and three were told to use none. Each worked alone, could open its page in a browser and stopped when it was satisfied. The files here are what they handed in, byte for byte.

**The short answer.** The skill made pages with fewer different gaps, no audit findings and no text that shifts when you use a control. It did not make them the favorites. Two blind reviewers compared three pairs each, and the skill’s page won two of the six comparisons, both slightly.

| Brief | Without the skill | With the skill |
| --- | --- | --- |
| **Fan.** Make a landing page for Hush, a quiet desk fan. Let people try the three speeds. Make it look premium. | [![A blue fan with two orange ribbons and an underlined speed selector](fan/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/without.html) | [![A pale blue fan with a red ribbon across its grille and a segmented speed selector](fan/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/with.html) |
| **Bakery.** Make a dashboard for my small bakery’s morning orders. I need to see what to bake next and mark orders ready. | [![A yellow croissant panel above a list of orders](bakery/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/without.html) | [![A steel tray with five raw baguettes beside a list of orders with a sign for each state](bakery/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/with.html) |
| **Tide.** Make a tide app for my phone. I want to know when it’s safe to walk over to the island and when I have to be back. | [![A sea chart above two large times](tide/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/without.html) | [![A verdict, two large times and a tide chart beside a path across the sand to an island](tide/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/with.html) |

Click a picture to use the page. Phone views are beside each file.

## What we measured

| 1280 × 720 px | Fan | Bakery | Tide |
| --- | --- | --- | --- |
| Different gap sizes, without → with | 32 → 11 | 17 → 6 | 14 → 7 |
| Different text sizes, without → with | 9 → 7 | 10 → 5 | 10 → 5 |
| Audit findings, without → with | 3 → 0 | 0 → 0 | 0 → 0 |
| Shifts while a control is used, without → with | 0 → 0 | 0 → 0 | 1 → 0 |
| Task completed | both | both | both |

At 390 × 844 the gap counts are 30 → 9, 16 → 6 and 13 → 7. The audit findings there are 2 → 0, 0 → 0 and 0 → 0, and the last row reads the same. All audit findings are controls lower than 44 px on the fan page made without the skill. The one shift is a button that jumps 107 px when you press it.

A gap is any padding, margin or grid gap the browser computed for a visible element. An automatic margin is leftover room and does not count. The skill asks for one declared scale, so a lower count is what it should produce. Fewer gap sizes make a page consistent. They don’t make it beautiful, as the reviews show.

**The last row is new.** The audit now operates every choice and slider on a page and reports text that changes its size or weight and controls that move. The sessions with the skill could run the same check on their own pages, so the zeros are what they aimed for.

**We corrected the audit after seeing this round.** It had flagged three things on the new tide app. Two were radio dots of 16 px inside labels that are 44 px high, and one was a label that only a screen reader reads. A press on the label works the radio button, and nobody sees the hidden label cut off. The audit now counts a radio button or checkbox together with its label and skips hidden text. Without this correction the tide app would show 0 → 3. No other number changed.

## What two blind reviewers said

Gemini 4 Neon and GPT-6.3 Astra, both at high effort, each saw anonymous screenshots of all three pairs at both widths. The letters were shuffled for each reviewer and nothing said how a page was made. They weighed four things equally: how fast you find the answer, craft, how specific the design is to its subject, and the fit on a phone. A tie was allowed.

| | Gemini 4 Neon | GPT-6.3 Astra |
| --- | --- | --- |
| Fan | **Without**, clear | **With the skill**, slight |
| Bakery | **Without**, clear | **Without**, slight |
| Tide | **With the skill**, slight | **Without**, clear |

**Why they split on the fan.** Astra liked the light, the metal and a speed switch that explains itself. Gemini preferred the other page for its separate sound curves and the better labelled view of the parts. Both found the single sound line on the skill’s page hard to read, because the three speeds run into each other.

**Why the bakery lost.** The other page shows what to bake, the deadline and the running oven on the first screen of a phone. On the skill’s page a large picture of a tray pushes the oven timer and its “Take out” button below that screen. Both reviewers praised its filters and how it marks what is baked.

**Why they split on the tide app.** Gemini liked that the verdict, the deadline, the path and the tide fit on one phone screen. Astra preferred the two deadlines on the other page. Both named the same fault. At 11:30 the skill’s page still shows 11:00 in its largest type, while the time to leave the island sits in a sentence above.

We found one more fault ourselves. If you press the tide chart beside its handle and drag, the browser selects the labels under it.

These faults are now checks in the skill.

## The rounds before

| Version | Comparisons won by the skill’s page | |
| --- | --- | --- |
| 2.1 | 6 of 6, four of them slightly | [Pages and reviews](https://github.com/vibecodooor/ui-ux-master/tree/v2.1.0/benchmark) |
| 3.0 | 2 of 6, one of them slightly | [Pages and reviews](https://github.com/vibecodooor/ui-ux-master/tree/v3.0.0/benchmark) |
| 3.1 | 2 of 6, both slightly | This page |

The briefs, the reviewers and the three pages made without the skill were the same every time.

After version 3.0 came out, a person used its fan page and saw at once what the audit and both reviewers had missed. The headline grew bolder and wider with each speed, from a weight of 200 to 292 to 415. Screenshots of a page at rest can’t show that. The skill had even suggested it, by asking for type that takes part in the scene. It now says the opposite, and the audit tries every choice. It has since found the same kind of fault in the tide app of that round and in one of our own examples.

The new pages fix what the reviewers named last time, such as grey states, a wrong count and an unexplained number. The score did not move, because the reviewers found the next weakness. Pictures still take room from the thing a person needs first.

## Limits

- Three briefs and one run per side show what happened once. They can’t tell you how often it happens.
- We wrote the new rules from faults on these same three briefs. A fair test of them needs other briefs.
- The model already designs well alone. Expect the largest difference in consistency and checked details.
- The sessions with the skill read it first, which takes longer and uses more tokens. We did not measure how much.
- We wrote the skill and chose the briefs. The reviewers are models. Your own brief is the better test.

## What we ran

Claude Opus 5.6 at high effort, in separate sessions with the same tools and folder rules. The request in the table was the whole brief. Every session was asked for one self-contained English HTML file for phone and desktop, with invented, location-neutral content. The sessions with the skill could embed its typeface.

Only the three pages made with the skill are new. Their sessions read the skill as it was in [this commit](https://github.com/vibecodooor/ui-ux-master/tree/f9de81ef97258534aba2a409b9e241c49a4740fe/ui-ux-master). We ran each brief once and published what came back.

Version 3.1 differs from that state in a few places. [SKILL.md](../ui-ux-master/SKILL.md) puts everything that is running or due on the first screen before any picture. The [light guide](../ui-ux-master/references/light.md) repeats that for tools. The [critique guide](../ui-ux-master/references/critique.md) gained three checks from these reviews. The [story guide](../ui-ux-master/references/story.md) keeps a drag from selecting text, and the [motion guide](../ui-ux-master/references/motion.md) explains why Safari can drop a press. The audit counts labels as described above. The Vesper example is new, and the list of examples has another order. We did not repeat the trials with these changes.

[replay.py](replay.py) opens all six pages offline, tries the three fan speeds, marks an order ready and takes it back, starts a bake, slows down the walk to the island, tries every choice, and writes the [results](results.json).

```sh
python3 benchmark/replay.py build/replay
```

The [first comparison](https://github.com/vibecodooor/ui-ux-master/tree/v2.0.0/benchmark), from version 2.0, tested first drafts without a browser. All products, orders and tides are invented. Do not cross a tidal path with either app.
