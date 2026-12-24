# Three briefs, with and without the skill

Six fresh sessions of the same model each got one brief. Three could use the skill and three were told to use none. Each session worked alone, could open its page in a browser and stopped when it was satisfied. The files here are what they handed in, byte for byte.

| Brief | Without the skill | With the skill |
| --- | --- | --- |
| **Fan.** Make a landing page for Hush, a quiet desk fan. Let people try the three speeds. Make it look premium. | [![A blue fan with two orange ribbons and an underlined speed selector](fan/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/without.html) | [![A sage fan with red ribbons and four round speed buttons](fan/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/with.html) |
| **Bakery.** Make a dashboard for my small bakery’s morning orders. I need to see what to bake next and mark orders ready. | [![A yellow croissant panel above a list of orders](bakery/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/without.html) | [![Trays drawn piece by piece beside a list of orders](bakery/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/with.html) |
| **Tide.** Make a tide app for my phone. I want to know when it’s safe to walk over to the island and when I have to be back. | [![A sea chart above two large times](tide/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/without.html) | [![The walk drawn as a line through the hours before the sea closes](tide/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/with.html) |

Click a picture to use the page. Phone views are beside each file.

## What we measured

| 1280 × 720 px | Fan | Bakery | Tide |
| --- | --- | --- | --- |
| Different gap sizes, without → with | 32 → 21 | 18 → 8 | 14 → 7 |
| Different text sizes, without → with | 9 → 13 | 10 → 6 | 10 → 4 |
| Audit findings, without → with | 3 → 0 | 0 → 0 | 0 → 0 |
| Task completed | both | both | both |

At 390 × 844 the gap counts are 30 → 19, 17 → 5 and 13 → 6. The audit findings there are 2 → 0, 0 → 0 and 0 → 0.

A gap is any padding, margin or grid gap the browser computed for a visible element. The skill asks for one declared scale, so a lower count is what it should produce. Fewer gap sizes make a page consistent. They don't make it beautiful. The fan page made with the skill uses more text sizes, because it sets each sound's name in a size that matches its loudness.

All findings are controls lower than 44 px on the fan page made without the skill. The audit first reported overlapping buttons on both bakery pages as well. Those were lists passing under a fixed tab bar, which is normal on a phone. We corrected the audit and measured all six pages again.

## What two blind reviewers said

Gemini 4 Neon and GPT-6.3 Astra, both at high effort, each saw anonymous screenshots of all three pairs at both widths. The letters were shuffled for each reviewer and nothing said how a page was made. They weighed four things equally: how fast you find the answer, craft, how specific the design is to its subject, and the fit on a phone. A tie was allowed.

| | Gemini 4 Neon | GPT-6.3 Astra |
| --- | --- | --- |
| Fan | With the skill, slight | With the skill, slight |
| Bakery | With the skill, clear | With the skill, slight |
| Tide | With the skill, clear | With the skill, slight |

They liked a lot in the pages made without the skill. Astra called the blue fan “the more premium art direction” and praised the tide map’s “exceptional subject-specific craft”. Both praised its exploded view of the parts.

They also found faults in the pages made with it. On the fan page, the headline and the speed buttons sit too far apart on a desktop. On the bakery page, orders that aren’t baked yet carry the same “Mark ready” button as the rest, and finished orders hide what was in them. The tide chart stops abruptly at the bottom of a desktop window.

We ran the tide review twice. The first time our fixed clock put one app in its “too late to walk” state while the other showed a safe crossing, and both reviewers marked it down for that state. Those verdicts are not in the table. The second time both apps had 2 h 15 min left on the island.

## Limits

- Three briefs and one run per side show what happened once. They can't tell you how often it happens.
- The model already designs well alone. Expect the largest difference in consistency and checked details.
- The sessions with the skill read it first, which takes longer and uses more tokens. We did not measure how much.
- We wrote the skill and chose the briefs. The reviewers are models. Your own brief is the better test.

## What we ran

Claude Opus 5.6 at high effort, in separate sessions with the same tools and folder rules. The request in the table was the whole brief. Every session was asked for one self-contained English HTML file for phone and desktop, with invented, location-neutral content. The sessions with the skill read a preview of version 2.1 and could embed its typeface. Version 2.1 differs from that preview in three files. The [critique guide](../ui-ux-master/references/critique.md) gained three checks for the faults the reviewers found. The audit no longer counts a fixed bar as an overlap, and the [finish guide](../ui-ux-master/references/finish.md) gained a sentence about it. We did not repeat the trials with these changes.

[replay.py](replay.py) opens all six pages offline, tries the three fan speeds, marks an order ready and takes it back, starts a bake, slows down the walk to the island, and writes the [results](results.json).

```sh
python3 benchmark/replay.py build/replay
```

The [first comparison](https://github.com/vibecodooor/ui-ux-master/tree/v2.0.0/benchmark), from version 2.0, tested first drafts without a browser. All products, orders and tides are invented. Do not cross a tidal path with either app.
