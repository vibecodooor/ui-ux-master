# Three briefs, with and without the skill

Each session of the same model got one brief. Three could use the skill and three were told to use none. Each worked alone, could open its page in a browser and stopped when it was satisfied. The files here are what they handed in, byte for byte.

**The short answer.** The skill made pages with fewer different gaps and no audit findings. It did not win every comparison. In this round both blind reviewers preferred the pages made without it for the fan and the bakery, and the page made with it for the tide app.

| Brief | Without the skill | With the skill |
| --- | --- | --- |
| **Fan.** Make a landing page for Hush, a quiet desk fan. Let people try the three speeds. Make it look premium. | [![A blue fan with two orange ribbons and an underlined speed selector](fan/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/without.html) | [![A green fan in window light with one red ribbon and a segmented speed selector](fan/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/fan/with.html) |
| **Bakery.** Make a dashboard for my small bakery’s morning orders. I need to see what to bake next and mark orders ready. | [![A yellow croissant panel above a list of orders](bakery/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/without.html) | [![A dark tray of raw loaves grouped by customer beside a list of orders](bakery/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/bakery/with.html) |
| **Tide.** Make a tide app for my phone. I want to know when it’s safe to walk over to the island and when I have to be back. | [![A sea chart above two large times](tide/without-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/without.html) | [![Two large times above a path across the sand to an island](tide/with-1280.png)](https://vibecodooor.github.io/ui-ux-master/benchmark/tide/with.html) |

Click a picture to use the page. Phone views are beside each file.

## What we measured

| 1280 × 720 px | Fan | Bakery | Tide |
| --- | --- | --- | --- |
| Different gap sizes, without → with | 32 → 9 | 17 → 7 | 14 → 11 |
| Different text sizes, without → with | 9 → 9 | 10 → 5 | 10 → 5 |
| Audit findings, without → with | 3 → 0 | 0 → 0 | 0 → 0 |
| Task completed | both | both | both |

At 390 × 844 the gap counts are 30 → 9, 16 → 7 and 13 → 9. The audit findings there are 2 → 0, 0 → 0 and 0 → 0. All findings are controls lower than 44 px on the fan page made without the skill.

A gap is any padding, margin or grid gap the browser computed for a visible element. The skill asks for one declared scale, so a lower count is what it should produce. Fewer gap sizes make a page consistent. They don’t make it beautiful, as the reviews show.

We changed the count after seeing the first result. It used to include automatic margins, which are the room left over beside an element and differ on every row. With them the tide app counted 18 instead of 11, more than the page made without the skill. Both bakery pages counted one more. The other pages did not change. The view that draws the gaps never counted leftover room at the sides, and now neither tool counts it anywhere.

## What two blind reviewers said

Gemini 4 Neon and GPT-6.3 Astra, both at high effort, each saw anonymous screenshots of all three pairs at both widths. The letters were shuffled for each reviewer and nothing said how a page was made. They weighed four things equally: how fast you find the answer, craft, how specific the design is to its subject, and the fit on a phone. A tie was allowed.

| | Gemini 4 Neon | GPT-6.3 Astra |
| --- | --- | --- |
| Fan | **Without**, slight | **Without**, slight |
| Bakery | **Without**, clear | **Without**, clear |
| Tide | **With the skill**, clear | **With the skill**, slight |

**Why the fan lost.** The page made without the skill takes the fan apart and shows it from four sides. The page made with it follows a strong first screen with a long table of sounds, and Gemini found its close-up of a blade roughly cut.

**Why the bakery lost.** The yellow panel gives the quantity, the deadline, the trays and the oven temperature in one glance. Its order list marks baked, baking and waiting with different signs. The page made with the skill writes every state in the same grey, shows two baguettes above a label that says three on a phone, and puts an unexplained “3” beside Orders.

**Why the tide app won.** The verdict and both deadlines come first on the phone. The times, the path, the tide and the calendar button fit on one screen.

We found one more fault ourselves. While you drag through the day in that tide app, the picture falls behind your finger. It catches up when the hand rests.

## The round before

Version 2.1 of the skill got the same three briefs. We compared its pages with the same three pages made without the skill, and the same two models reviewed them. Both picked the skill’s page all three times, four of the six by a slight margin. [Those pages and reviews](https://github.com/vibecodooor/ui-ux-master/tree/v2.1.0/benchmark) are still online.

So the newer skill did worse in two of three comparisons. One run per brief can’t say whether that is chance. It does show where to look. The newer pages spend their effort on one lit scene, and the reviewers missed the story around it. These faults are now checks in the skill.

## Limits

- Three briefs and one run per side show what happened once. They can’t tell you how often it happens.
- The model already designs well alone. Expect the largest difference in consistency and checked details.
- The sessions with the skill read it first, which takes longer and uses more tokens. We did not measure how much.
- We wrote the skill and chose the briefs. The reviewers are models. Your own brief is the better test.

## What we ran

Claude Opus 5.6 at high effort, in separate sessions with the same tools and folder rules. The request in the table was the whole brief. Every session was asked for one self-contained English HTML file for phone and desktop, with invented, location-neutral content. The sessions with the skill could embed its typeface.

Only the three pages made with the skill are new. They come from the state of version 3.0 before its last edits. The three pages without it are the ones from the earlier round.

Version 3.0 differs from the skill those sessions read in five files. The [critique guide](../ui-ux-master/references/critique.md) gained five checks from the reviews. The [motion guide](../ui-ux-master/references/motion.md) explains the lag in the tide app and how to avoid it. The [interface guide](../ui-ux-master/references/interaction.md) says how to name many buttons that share one label. The gap view ignores automatic margins, which corrects one number in the [standards guide](../ui-ux-master/references/standards.md). We did not repeat the trials with these changes.

[replay.py](replay.py) opens all six pages offline, tries the three fan speeds, marks an order ready and takes it back, starts a bake, slows down the walk to the island, and writes the [results](results.json).

```sh
python3 benchmark/replay.py build/replay
```

The [first comparison](https://github.com/vibecodooor/ui-ux-master/tree/v2.0.0/benchmark), from version 2.0, tested first drafts without a browser. All products, orders and tides are invented. Do not cross a tidal path with either app.
