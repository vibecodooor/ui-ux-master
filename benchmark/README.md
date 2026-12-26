# Six sealed briefs, with and without the skill

For the separate comparison of versions 4.0 and 4.1, see [four briefs for folding phones](fold/README.md).

We wrote six briefs and a rule for the result before any part of version 4 existed. Then we rewrote the skill on other briefs, froze it, and opened the six. A fresh session built each page. Two fresh reviewers used both pages of a pair without knowing which was which.

**The short answer.** The reviewers chose the skill’s page in eleven of the twelve comparisons. Two of those choices were close. The rule asked for at least 9.

| Brief, word for word | Without the skill | With the skill | Neon | Astra |
| --- | --- | --- | --- | --- |
| Make a landing page for Plover, a folding kayak that fits in a backpack. People don't believe it's a real boat, so convince them. | [![A paddler in an orange and white kayak on a misty lake](kayak/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/kayak/without.html) | [![A paddler beside a jetty with a bus stop and a backpack](kayak/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/kayak/with.html) | **With**, clear | **With**, clear |
| Make a website for my piano lessons. Adults who have never played should dare to book a first lesson. | [![A pink piano with an open music book above its keys](piano/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/piano/without.html) | [![A yellow page above a keyboard with five numbered keys](piano/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/piano/with.html) | **With**, clear | **With**, clear |
| I manage 14 rental apartments alone. Make a page that shows me which rents are late and which repairs are open. | [![Three dark houses with lit windows above a list of late rents](rent/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/rent/without.html) | [![Late rents in yellow beside open repairs in pink](rent/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/rent/with.html) | **With**, clear | **With**, clear |
| Make a phone app for new parents who share the night shifts. They need to know whose turn it is and when the baby last ate. | [![Two phones with an embroidered bed and a swaddled baby](night/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/night/without.html) | [![A bed from above with one lit side and the time since the last feed](night/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/night/with.html) | **With**, clear | **With**, clear |
| Make a dashboard for our climbing gym's front desk. I need to see how full each area is and check people in fast. | [![Climbing walls with holds in green, amber and red above a list of people](climb/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/climb/without.html) | [![Six climbing walls above very large numbers of free places](climb/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/climb/with.html) | **With**, slight | **With**, clear |
| Make a phone app for splitting a restaurant bill with friends when everyone had something different. | [![A bill marked with highlighter pens](bill/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/bill/without.html) | [![A bill cut into one colored column per friend](bill/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/bill/with.html) | Without, clear | **With**, slight |

Click a picture to use the page. The files are what the sessions handed in, byte for byte. A phone view lies beside each one. **With** means the reviewer would hand the client the page made with the skill.

## Four more briefs, written by another model

After the skill was frozen, GPT-6.3 Astra wrote a list of briefs from a description of the format alone. We took the first four that shared no subject with an earlier brief. This round came before the sealed one.

| Brief, word for word | Without the skill | With the skill | Neon | Astra |
| --- | --- | --- | --- | --- |
| I work the desk at a marina. When a boat comes in early, I need to find a slip it fits in and make sure nobody else is due there before it leaves. | [![A chart of piers with boats](marina/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/marina/without.html) | [![A very large slip number beside a drawing of a hull](marina/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/marina/with.html) | **With**, clear | **With**, clear |
| I knit on the train and often have to put everything away in a hurry. I want to check my phone on the ride home and know which row to do next. | [![A drawing of knitted fabric with the row below](knitting/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/knitting/without.html) | [![A row of knitting with a large counter](knitting/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/knitting/with.html) | **With**, clear | **With**, clear |
| We grow a dozen kinds of pears, but most people at our farm stand buy the same two. We'd like a website that gets them curious enough to book a spot at our autumn tasting. | [![Ten pears in a row](pears/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/pears/without.html) | [![Pears on a yellow plate, two of them eaten](pears/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/pears/with.html) | **With**, clear | **With**, clear |
| I produce a live radio show. When an interview runs long, I need to work out which songs we can still play before the news starts on the hour. | [![A calm list of songs that still fit](radio/without-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/radio/without.html) | [![A large countdown beside blocks of songs](radio/with-1280.jpg)](https://vibecodooor.github.io/ui-ux-master/benchmark/radio/with.html) | **With**, clear | Without, clear |

The skill’s page won 7 of 8. We left one brief of the list out before any page was built. It asked for a way to get hesitant adults to a first choir rehearsal, which is close to a dance class the skill had already won with.

## Why pages won and lost

[Every review, word for word](reviews.md)

- **They won by working.** All ten pages made with the skill save what you enter. Of the ten without it, six save nothing, so a reload erases it.
- **They won on the first screen.** All late rents and open repairs, all six walls and the waiting list, the price beside the piano.
- **They did not win on beauty alone.** Reviewers called the climbing page without the skill the more elegant one, the bill app without it the more charming one and the knitting app without it the most beautiful.
- **The radio page lost once.** It suggested two songs where three would fit. The scripts test whether controls work. Nothing tests whether the suggestion is the best one.

Faults the reviewers named on pages made with the skill, which this version does not fix:

- When the tip is removed from a bill that was already settled, the summary says someone “gets -3.70 back”.
- With too much weight the kayak’s bags run into the input field on a phone.
- Walls on the climbing page are squashed on a phone, and a nearly full wall looks like an open one.
- The bill app has no field for tax or a service fee and splits a shared dish only into equal parts. That cost it one of its two comparisons.
- The two parents’ phones only share a feed by copying and pasting a message.
- On the night app a message covers part of the status bar when you move the changeover slider, and it says “Mara’s turn” where “Your turn” would be quicker to read.
- The reminder box on the rent page cuts off its last line.
- “Next free first lesson” on the piano page can be read as a lesson that costs nothing.

## What it costs

Average per page, helpers included, pauses left out:

| | Without | With the skill |
| --- | --- | --- |
| Minutes | 11 | 33 |
| Tokens the model wrote | 59,000 | 161,000 |
| New tokens it read | 187,000 | 851,000 |
| Tokens it read again from the cache | 1,596,000 | 8,384,000 |
| Helpers it started | 0.0 | 5.0 |

So this compares a skill plus the extra work it asks for with a session that stops when it is satisfied. We did not test what a session without the skill does when it is told to work three times as long.

## How the version was made

Everything below was compared with pages made without a skill by the same kind of blind reviewers.

| Version | Won | Briefs |
| --- | --- | --- |
| 3.1, the released skill | 3 of 12 | bikes, plants, sauce |
| Rewrite by GPT-6.3 Astra | 0 of 12 | the same |
| Rewrite by Gemini 4 Neon | 4 of 12 | the same |
| Rewrite by Claude Opus 5.6 | 7 of 12 | the same |
| First merged version | 13 of 16 | the same and two new ones |
| Second merged version | 6 of 8 | four new ones |
| **Version 4** | **7 of 8** | the four above, written by Astra |
| **Version 4, sealed** | **11 of 12** | the six at the top |

The first merged version was written by someone who had read the reviews of three of its briefs, so its score says less. In the first rows each reviewer ranked several pages at once. [history.json](history.json) has every order. Version 4 was never compared directly with version 3.1.

## Limits

- Six briefs with one page per side show what happened once. Both reviewers agreed on five of the six briefs, so twelve comparisons are not twelve independent results.
- We wrote the sealed briefs, and the same person and model merged the skill afterwards. No brief or hint from them went into it, but we knew they existed. The file with the briefs says that no author of a candidate sees them. That is true for the three separate rewrites and not for the merged versions.
- Claude Opus 5.6 built all pages and took part in writing the skill. Gemini 4 Neon and GPT-6.3 Astra each wrote one of the rejected rewrites and were also the reviewers, in fresh sessions without that knowledge. People may choose differently.
- We tested tools, web pages and phone apps. Posts, posters, charts, foldable screens and changes to an existing product are not tested.
- At 22:59 a usage limit cut off eight of the twelve sealed sessions, six with the skill and two without. All eight continued in the same session four hours later with the words “Continue where you left off.” Nothing was started again.
- While it checked the rent page, one helper left a small script outside its folder. Look at what your agent leaves behind.

## What we ran

Claude Opus 5.6 at high effort built every page, in separate sessions with the same folder rules and the same tools: a browser it could control, and Blender for those that looked for it. The brief was the whole request, plus the conditions that the page is one self-contained English file with invented content for 390 and 1280 px. Sessions could take up to about 45 minutes and start helpers. The session logs show that no session without the skill opened any skill, and none looked at another folder of the test.

Gemini 4 Neon and GPT-6.3 Astra, both at high effort, opened both pages in a browser, did what the client would do and named the page they would hand over. There were no ties. The letters were drawn anew for each reviewer.

- [The sealed briefs](sealed-briefs.md), written at 17:43 on 24 December 2026. The SHA-256 of the file is `5911d6c8d90be76bdde58052308e3527f8fa9b60ac1241c129ece5dd4fd074f2`.
- [The rule and the notes we kept while testing](rule.md). There m1 and m2 are the merged versions and m3 is version 4.
- [Minutes, tokens and choices of every page](results.json)
- [The test of version 3.1](3.1.md), with three older briefs

Both rent pages happen to save under the same name in your browser. If one looks wrong after you used the other, open it in a private window. The typefaces in the pages are under the SIL Open Font License, among them National Park in the pear page made without the skill. All products, people and figures are invented. Don’t plan a trip on the water with any of these pages.
