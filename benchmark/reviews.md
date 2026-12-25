# What the reviewers wrote

Word for word. A and B were drawn anew for each reviewer. The line above each review says which was which, and no reviewer saw it.

## Climb, Gemini 4 Neon

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**Certainty:** A > B — slight

**Page A**
Its strongest point is that at 1280 × 800 the entire front desk fits in one unscrolling viewport with huge, cross-counter counts and real operational workflows: checking someone out of a full Cave immediately updates Cave to `1 — kept for Nell` and lights up Nell's waitlist card in yellow, clicking any wall opens a `Head count` reconciliation tool that flags un-scanned exits, and `Use it for our gym` replaces the demo with the client's own persistent areas and members. Its most serious weakness is at 390 × 844 in the initial view, where packing all six walls into a 2 × 3 grid squashes the wall silhouettes and creates mismatched hold scales across neighbouring tiles (tiny white dots in Cave beside chunky blue hexagons in Auto-belays), while typing in search pushes the wall view almost completely off-screen. In addition, at 1280 × 800 in the default and search states, a nearly-full wall (`Auto-belays, 1 last of 8`) shares the same cobalt plinth as open walls with only a thin red top stripe, and the printed `1`–`6` area numbers do not trigger while focus stays in the search box.

**Page B**
Its strongest point is its refined, climbing-specific visual hierarchy and check-in speed: organic holds with bolt holes, unmistakable sage/amber/red fullness states with hollow `Leaving soon` holds, one-click upcoming class check-ins on the idle left rail at 1280 × 800, a zero-modal inline three-Enter `New guest` flow, and an excellent 390 × 844 mobile layout that re-orients all five walls into clean, proportional horizontal rows above the fold. Its most serious weakness is that it stops short of a complete front-desk tool and loses sight of occupancy on desktop: at 1280 × 800 the fifth row of `Everyone in` is clipped at the bottom and scrolling the list (or clicking `Show all`) scrolls the climbing walls and capacity headline completely out of view. It also lacks any waitlist when `Lead` is full, manual headcount adjustment, member editing, booking creation, or a way to set up and persist the client's own gym, alongside minor state slips such as an empty left sidebar after clicking `New guest` at 1280 × 800 and a mismatched `Type a few letters, or scan a card.` hint under `Guest’s full name` at 390 × 844.

**What Page A still lacks to be outstanding:** Page A needs a dedicated horizontal wall layout at 390 × 844 to eliminate its squashed 2 × 3 silhouettes, paired with a distinct warning color for nearly-full areas and a faster inline flow for new guests and upcoming classes.

## Climb, GPT-6.3 Astra

*A is the page without it, B is the page with the skill.*

RANKING: B > A

**Confidence — clear.**

**B.** The bold climbing-wall graphics make availability immediately visible at both sizes, and the 390px layout fits all six areas and the waiting list above the fold. Checking someone out of the full Cave automatically highlighted the next waiting climber and offered one-tap admission. The biggest weakness is that the oversized numbers can be ambiguous when booking information replaces the free-capacity label, particularly on mobile.

**A.** The most elegant visual design, with distinctive climbing holds, explicit occupancy figures and excellent one-click class check-in at 1280px. At 390px, the class roster falls below the initial viewport, and its confirmation and Undo controls can be offscreen. More seriously, reloading at either size erased my check-ins and restored the original occupancy figures.

**What B still needs:** Shared, synchronized occupancy across desk and mobile devices, since its setup explicitly says records remain in one browser.

## Rent, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

Confidence: B > A — clear.

**Page B**
On both the initial 1280×800 and 390×844 screens, Page B answers the whole request above the fold without scrolling, pairing "They owe you" and "You owe them" across a dynamic bridge for apartments with both problems (Apt 3 at load, and Apt B once a repair is added) that even folds the open repair into the tenant's reminder draft. Its everyday workflows hold up across every tested state, including bulk-paste setup ("Start with my own" → "Paste a list"), promise-to-pay dates, "Wait for a part" and overdue-visit "Rebook" states, vacant-unit turnover, search, and non-jumping strike-through checkoffs with removable history entries. Its most serious weakness is visual glare paired with a few understated affordances: solid saturated yellow and pink drawers (seen in the Apt 3 "Remind" and Apt 6 detail drawers at 1280×800 and 390×844, where the fixed-height reminder box also clips "Thank you," at the bottom) are tiring to read, and entering a partial payment or editing a booked repair (such as Apt C or Apt 4) depends on realizing the row itself is clickable.

**Page A**
Page A's strongest point is its calm, distinctive presentation in the 1280×800 initial and all-clear states, where the 14-apartment building silhouette (red left pane for late rent, amber right pane for open repairs, dynamically rebuilt when adding your own buildings) and the shared "Today" timeline make overdue duration and upcoming visits immediately readable. Every dialog at both 1280×800 and 390×844 is crisp and uncluttered, with explicit "Record payment" and "Change" buttons on the rows. Its most serious weakness is slow access to half the answer paired with thinner daily operations: the tall hero pushes all five open repairs below the fold on the initial 1280×800 screen and hides two of three late rents plus all repairs on 390×844, while "Enter my own apartments" requires filling 14 dialogs one by one without bulk paste, past payments in the Apartment 7 dialog cannot be corrected or removed after the single Undo toast, repairs have no delete option, and Apt 7's reminder ignores its open repair.

**What the best page still lacks**
To be outstanding, Page B needs calmer, less glaring drawer surfaces with a reminder textarea that fits the full message without clipping, plus a clear on-row cue for partial payments and editing already-booked repairs.

## Rent, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**Confidence — clear**

**A.** At both 390 and 1280, every overdue rent and open repair fits on the first screen. The split-color apartment 3 immediately connects the unpaid rent with the urgent heating problem, and importing all 14 apartments took a single paste. The biggest weakness is the crowded phone layout, where small status text and tightly packed payment and repair controls compete for attention.

**B.** The interactive buildings are beautiful and genuinely useful, and the desktop timelines make overdue durations easy to compare. At 390, the illustration occupies so much space that only one complete rent entry appears before scrolling, with the urgent radiator repair considerably farther down. Entering 14 apartments also required completing 14 separate forms.

**What A still needs.** Give the mobile rows more breathing room and make the payment and repair controls easier to distinguish without sacrificing the immediate overview.

## Kayak, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

Confidence:
- B > A: clear

**Page B**
Its strongest point is the immediate, tangible physical credibility across the whole story: in the hero at both 1280×800 and 390×844, the detailed 3D kayak on realistic water next to a jetty, bus stop, and backpack folds and unfolds cleanly onto the dock planks in under three seconds, and the follow-up proof (the cut-open 20 cm pack diagram, the "Why it can't fold up with you in it" mechanical callouts, the cross-section overload warning carried down to the order card, and the `localStorage`-persisted multi-boat reservation flow) systematically dismantles every doubt. Its most serious weakness appears on mobile at 390×844 in the weight simulator's overloaded states (165–200 kg), where the stacked orange drybags collide with the bottom border of the kg input box, the kayak's bow and stern clip off both screen edges while the front view disappears, and hiding the Order button leaves an awkward empty red void; at 390×844 the bus comparison graphic also crops away everything except the front nose of the bus, making the scale visual harder to read at a glance.

**Page A**
Its strongest point is its disciplined, mobile-clean editorial craft and interactive diagrams: at both 1280×800 and 390×844, the "Load it until you're nervous" calculator (with the toggleable dog, tent, and skeptical friend) stays unclipped and legible even at the 238 kg overload state, and the magnified 0°–180° living-hinge diagram clearly explains why the crease won't snap. Its most serious weakness is that the chunky, flat-shaded low-poly 3D boat and blocky figurine (prominent in the hero at both 1280×800 and 390×844 and oversized in the final reservation block) look more like a toy than a real seaworthy kayak—directly working against the client's goal of proving it is a real boat—compounded by a sluggish ~10-second fold animation when pressing "Fold it up" and a packed-backpack state where the paddler still holds a full-length assembled paddle despite the copy describing a four-part paddle.

**What the best page still lacks**
To be outstanding, Page B needs to rework its 390×844 mobile layouts for the overloaded weight simulator (preventing the stacked bags from hitting the input box and keeping the full hull readable) and the bus scale comparison (showing enough of the bus to read immediately, plus matching color keys on the 10.3 kg breakdown list).

## Kayak, GPT-6.3 Astra

*A is the page without it, B is the page with the skill.*

RANKING: B > A

**Confidence: clear.**

**B.** At both sizes, the bus-stop headline, backpack on the dock and detailed kayak make the proposition instantly memorable. The packing diagram and structural close-up answer specific doubts, and the 390px load calculator gives an unmistakable warning when overloaded. Its biggest weakness is the final folding transition at both sizes, where the folded hull disappears while the backpack remains unchanged, skipping the very moment a skeptic wants to see.

**A.** The continuous transformation from paddling to wearing the backpack is excellent at both sizes, and the interactive hinge makes the construction easy to understand. The simpler, angular artwork makes the boat feel more like a toy. At 390px, adding a passenger pushed the overload warning below the visible controls, weakening an otherwise engaging demonstration.

**What B still needs:** An uninterrupted real-world demonstration of someone unpacking, assembling and paddling the kayak would give skeptics the evidence the illustrations alone cannot provide.

## Piano, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

Certainty: B > A: clear

**Page B (Left Hand Later)**
Its strongest point is how fast it turns hesitation into action on the first screen at both 1280×800 and 390×844: it puts the next free slot (`Saturday 2 January, 10:00`), the €30 pay-at-the-end rule, and the 15-minute walk-out guarantee right beside a five-key guided keyboard where 15 taps play a full tune, rewrite the hero headline to "You just played a whole tune," and unlock "Add Nell’s left hand" with animated key presses and zero layout jump. Every downstream booking state is equally solid at both sizes, including live slot sync across the sticky bottom bar, "None of these suits me" wish submission, reload persistence that updates the hero to "See your booking," `.ics` download feedback ("Calendar file saved"), rescheduling ("Move to..." / "Keep..."), and cancellation with "Undo." Its most serious weakness appears in the crimson timeline section at 1280×800 in the default scrolled state, where the section heading ("The left hand comes in at minute 38. It's Nell's.") sits below the staff diagram and captions instead of introducing them, and the later Lesson 1/3/5 progression band offers only static diagrams rather than playable audio.

**Page A (Orla Penhallow)**
Its strongest point is its cohesive, gentle craft—especially the playable Lesson 1, 10, and 40 audio cards with live moving playheads at both 1280×800 and 390×844, plus the way your own improvised black-key melody gets carried all the way into the booking confirmation ("Samira's first piece") inside an open-diary spread where your name appears live on the chosen slot. Its most serious weakness shows up when completing and playing back the hero piece at 390×844: finishing the 8-bar loop (which takes over 20 seconds of steady playing before `Play it back` and `Start over` appear) expands the hero card so the top line of the headline ("Never played") clips behind the sticky header, and clicking `Play it back` shrinks the button to `Stop` with a play-triangle icon still attached while reflowing `Start over` onto a new line. Beyond that, booking state disappears on page reload and there is no way to request an unlisted time or cancel a booking in the page.

**What the best page (B) still lacks to be outstanding:**
Page B would be outstanding if its Lesson 1, 3, and 5 band let beginners hear playable audio examples of that progression alongside moving the desktop minute-38 heading above its staff diagram.

## Piano, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**Confidence: clear**

**A** — At both sizes, the bold yellow piano and five numbered keys turn a beginner’s fear into an immediate achievement. Finishing the tune reveals that you’ve already experienced minute 12 of the lesson. The booking survived a reload, and changing or cancelling it was easy on mobile. Its biggest weakness is the desktop phrase “Next free first lesson,” which suggests a free lesson despite the €30 price underneath.

**B** — The open music book and live duet make a beautiful, personal introduction at both sizes. On mobile, the generous keys and reassuring invitation to improvise make starting particularly easy. The serious weakness is that both sizes promised an email confirmation offline, then showed my confirmed appointment as available again after reloading.

**What A still needs** — A genuine reservation confirmed by Nell, beyond the current on-device record, would make the experience outstanding.

## Night, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

Confidence:
- B > A: clear

**Page B**
Strongest point: Page B is a complete, usable night-shift phone app that answers whose turn it is and when the baby last ate at a glance at 390 × 844 ("Mara’s turn until 7:00 am", "Wren ate 2 h 7 min ago", and "Start feed / right side next"), while letting real parents set their own names, shift hours, ml/oz units, 14-night `.ics` wake-up files, and persisted feeds through `Start your own` and the `Shifts` and `Feeds` tabs at both 390 × 844 and 1280 × 800. Every interactive state works reliably across both viewports, including one-feed or full-shift swaps with explicit partner confirmation (`Swap turns`), editing or logging past feeds with a visual bottle-fill gauge (`Already ate` and `Done` on Bottle), and offline partner handoff messages (`Send` / `Paste theirs`). Most serious weakness: At 390 × 844 on the `Shifts` tab, moving the changeover slider triggers a top toast (`Changeover at 1:00 am`) that partially overlaps and clips the sticky status bar beneath it, and the main `Now` screen always speaks in the third person ("Mara’s turn" / "Joel’s turn") with a flatter, boxier bed-and-crib illustration than Page A.

**Page A**
Strongest point: Page A has extraordinary visual warmth and tactile craft at both 390 × 844 and 1280 × 800, combining stitched lettering, a cozy quilted bed where dragging the blanket requests a swap, a sleeping baby who moves onto your pillow during `Start feed`, and a 1280 × 800 side-by-side dual-phone view showing live two-parent swap consent ("Waiting for Ivo" beside "I’m up, I’ll take it"). Most serious weakness: It is a hardcoded concept demo rather than a usable app—in `Settings` at 390 × 844 and 1280 × 800 you cannot rename Nell, Ivo, or Pim, set clock-based shift windows, or switch units, and reloading the page wipes every logged feed back to the 03:12 sample state. In addition, closing `Settings` at 390 × 844 leaves ~345 px of stray scroll space below the screen, so finishing a feed in "Only when you swap" mode scrolled the phone frame down by 309 px, cutting off the top half of the bed and leaving an empty dark void beneath the buttons.

**What the best page still lacks**
To be outstanding, Page B needs an optional "this phone belongs to" first-person view ("Your turn" / "You can sleep") paired with a warmer, more finely illustrated bed-and-crib scene and a toast banner that does not collide with the sticky mobile header.

## Night, GPT-6.3 Astra

*A is the page without it, B is the page with the skill.*

RANKING: B > A

**B over A — clear.**

**B.** At 390 × 844, the oversized lettering and illustrated bedding make the current parent, shift end and last feed immediately legible. Personalized shifts and feeding history survived reload, and I successfully transferred a feed from the phone layout to a separate desktop session. Its biggest weakness is that sharing requires manually copying and pasting a long message, an awkward chore at 3 a.m.

**A.** The textured blankets, embroidered lettering and swaddled baby give it exceptional warmth. At 1280 × 800, the two parents’ views and shared timeline make accepting or declining a handoff particularly intuitive. Its decisive weakness is that reloading at either size erased my saved feed and restored the original night, undermining trust in the app’s central answer.

**What B still needs:** Automatic synchronization between parents’ phones so either parent can trust the latest feed and shift without transferring a message.

## Bill, Gemini 4 Neon

*A is the page with the skill, B is the page without it.*

RANKING: B > A

B > A: clear

**Page B**: Its strongest point is the highlighter-on-receipt interaction on the initial bill screen at 390×844 (and paired live with the split summary at 1280×800): picking a friend's highlighter barrel lets you tap individual dishes, claim separate units on compact multi-quantity rows like `3 Lager`, split dishes unevenly by portions in the `Tiramisu` edit sheet, and include proportional tax and fees straight on the bill. Its most serious weakness appears under long names and crowded splits—at both 390×844 and 1280×800, renaming the first guest hits a 16-character cap (`Maximiliane-Soph`) that pushes the `Send` link onto an orphan row below `Paid Maximiliane-Soph back`, while using `Split between all` crowds tiny five-way initials (`No To Id We Pr`) directly behind the right-aligned prices on `2 Red wine` and `2 Espresso`. It also caps groups at 8 people in `Who's at the table`, lacks an explicit copy button inside the `Copy this message` modal after tapping `Send the split` at 390×844, and briefly flashes chaotic stacked color rectangles over the cards during the mobile `See the split` transition.

**Page A**: Its strongest point is its bold editorial clarity and edge-case durability—at 390×844 on `Shares` it immediately shows each friend's balance in proportional color bands above a thumb-friendly unassigned-dish prompt, at 1280×800 it scales every dish block by cost inside each person's column, and it handles 10 people, full-length names like `Maximiliane-Sophie`, vouchers, and post-payment overpayment balances (`Paid 28.58, is owed`) without breaking. Its most serious weakness is missing core restaurant-bill mechanics in `Tip & bill` and `Change dish` at both 390×844 and 1280×800: there is no tax or service-fee field to distribute proportionally (`Total printed on the bill, before tip` only warns about a shortfall), and shared dishes can only be split equally rather than by uneven portions. On a phone at 390×844, adjusting already-assigned dishes also forces a trip from `Shares` to `Dishes` (where the bottom name bar overflows off the right edge with no scroll indicator at 5+ people), and the `Start your own bill` empty state at 1280×800 strands the vertical dot perforation against the far-left edge of a vast blank canvas.

**What the best page still lacks to be outstanding**: Lifting the 8-person and 16-character name caps, preventing multi-way split labels from colliding with prices or wrapping card actions, adding a one-tap copy button to the share sheet, and tightening the mobile `See the split` transition would make Page B truly outstanding.

## Bill, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**A over B — slight**

**A.** At 390 × 844, the oversized balances and one-dish-at-a-time prompts made splitting a real dinner exceptionally quick. At 1280 × 800, the colored columns doubled as itemized receipts. Its weakest moment came after removing a tip from a settled bill at both sizes. It correctly calculated that Ana was owed 3.70, yet the summary said Ben “gets -3.70 back” and the group message still asked everyone to pay him.

**B.** The highlighter pens and gingham background make this the more charming design, and the uneven-portion editor worked beautifully at both sizes. On mobile, starting a new bill retained all five sample diners, making setup unnecessarily tedious. More seriously, removing the tip after Ana had paid €22.20 erased her payment status and asked her to pay another €18.50 at both sizes.

**What A still needs:** Give friends a simple way to assign unequal portions of a shared dish and make every settlement message reflect the actual direction of payment.

## Marina, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

B > A: clear

**Page B**
Its strongest point is that it pairs an unmistakable, glanceable marina-desk design with a genuinely usable tool the client can adopt immediately: on load at both 1280 × 800 and 390 × 844, the oversized **B5** recommendation, scaled hull-and-keel clearance diagram (which dynamically shows tight fender clearance on **B6** and piling overhang in the 60 ft **None** state), yellow dock-movement strip (`Gone` / `Here` with inline `Undo`), and `Clear the sample, use my slips` flow let a real desk clerk enter their own slips in bulk, add bookings, check in walk-ins, handle split stays (`Use B1, then B3`), and keep changes saved locally. Its most serious weakness is scroll-target clipping and mobile timeline crowding: tapping a lower slip such as **B6** in "The other slips" at 390 × 844 or **Quiet Company** in the Boats ledger at 1280 × 800 scrolls partway into the orange hero panel, cutting off the top headline, while at 390 × 844 the timeline header ticks (`| Mon| Tue | Wed|`) crowd together and labels like `Empty until Mon 2...` on **C5** truncate. It also lacks any spatial pier map showing where each slip sits in the harbor.

**Page A**
Its strongest point is the domain-authentic nautical-chart presentation and immediate spatial clarity: at 1280 × 800 on initial load, the one-row boat/dimension/departure bar, bathymetric low-tide contour plan across Piers A–D, ghost-hull previews when inspecting any slip (such as **A1** or **B10**), `If they can wait` grouping, and ready-to-read radio callout (`Tell the skipper`) after placing **Kittiwake** in **B16** make finding and communicating a slip effortless. Its most serious weakness is that you cannot hand it to a client to run their own marina: there is no way at either 1280 × 800 or 390 × 844 to enter your own slips, add bookings, or mark boats in/out, and reloading resets all assignments back to the fixed Tollen Cove Marina sample data. On mobile (390 × 844), the pier map is buried below the entire timeline, and tapping a slip on the map (such as **C14** or occupied **C5**) jumps to the middle of the timeline table instead of the detail card at the top, leaving the user with no visible explanation of why an occupied slip is unavailable.

To be outstanding, Page B still needs a compact top-down pier plan with plain-language skipper directions (like pier side and slip count from shore) and a clean scroll-to-top fix when inspecting slips from further down the page.

## Marina, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**Confidence: clear**

**A.** The oversized slip number, distinctive boat illustration and explicit clearance figures make the answer immediate at both sizes. Extending Saltmarsh Annie’s stay correctly changed the recommendation from B5 to C2, and assignments survived reloading. The most serious flaw appeared on both screens when reassigning an overdue boat at 10:40 AM produced a confirmed departure of 10 AM that same day.

**B.** The interactive marina map at 1280 × 800 is excellent, and the 390 × 844 recommendation card gives the desk everything needed to direct the skipper. However, both sizes accepted a one-hour turnaround despite my six-hour margin setting, and reloading erased confirmed assignments. The phone map also requires considerable scrolling.

**What A still lacks:** Reliable departure validation across every reassignment path and a shared booking record that keeps multiple desk devices synchronized.

## Knitting, Gemini 4 Neon

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**Confidence:** A > B — clear.

**Page A**
Its strongest point is how thoroughly it fits a real train commute from first glance through long-term use: at 390×844 and 1280×800 in the initial Row 61 state, after tapping `Stop mid-row`, and when scrolled to `4 rows before your stop`, it combines a thumb-level one-tap `Stop mid-row` save (`Saved mid-row. Pack up.`), a live arrival-time cutoff (`9:33, your stop`), plain-language row text with automatic shorthand explanations (`C6F`, `k2tog`), shaping alerts, `See the back`, and full add/edit/remove management across cables, lace, ribs, garter, and rounds. Its most serious weakness is visual crowding on a phone: at 390×844 in the initial Row 61 view, the dark `- 7 +` counter covers nearly half the swatch and the fixed `Row 61 done / Stop mid-row` bar rides over the upcoming-row list and footer note as you scroll through `4 rows before your stop` and `On your needles`. In addition, when you slide the needle dot in the `Stop mid-row` state at 390×844, it only gives an approximate stitch count (`About 16 of 64 stitches knitted`) without highlighting where you left off in the row's written steps.

**Page B**
Its strongest point is the calm, zero-scroll craft of its stitch-accurate canvas: at 390×844 and 1280×800 on the initial `Kite scarf` screen, while dragging the pink stitch marker, and inside `Doesn't match your knitting?`, it flips accurately between right and wrong sides, lets you visually step rows until the picture matches your wool, and crosses off finished stitch groups (`K8`) while naming the exact remainder (`Next: P1, K8.`). Its most serious weakness is how quickly it falters once you leave the 23-stitch knit/purl demo: at 390×844 after creating an 80-stitch project (`Plain sweater`, row 10) or a 40-stitch repeat (`Chunky rib scarf`, row 25), the 1:1 fabric shrinks into a narrow strip above mostly empty screen, `*rep*` instructions lose chunk-level highlighting when dragging the marker, and there is no one-tap mid-row stop button for packing up in a hurry (even right after tapping `Row 47 done` at 390×844 and 1280×800, the marker vanishes for ~1 second mid-animation while the text already tells you to slide it). Worse for everyday ownership, `Your projects` at 390×844 and 1280×800 has no way to edit a project after saving or to remove the sample `Kite scarf`.

**What Page A still lacks to be outstanding:**
Easing the 390×844 visual density—especially keeping the swatch overlay less intrusive and preventing the fixed action bar from crowding scrolled sections—while tying its `Stop mid-row` slider to highlight the exact unfinished step in the row instruction would make Page A truly outstanding.

## Knitting, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: A > B

**A over B — clear.**

**A.** At 390 × 844, “Stop mid-row” saved my place immediately, and reopening told me to finish that same row. The bold typography, knitted cables and departure-time estimate feel designed for this commuter. Its biggest weakness is the crowded phone screen, where the correction panel covers much of the knitting and competes with the instructions.

**B.** The most beautiful design at both sizes. The stitch marker, crossed-off instructions and illustrated fabric make resuming exceptionally intuitive. But at 390 × 844, adding my own project required both the stitch count and total row count, and my 96-stitch cowl shrank into a shallow strip with little visible detail.

**What A still lacks:** A clearer mid-row view that highlights the next stitch directly in the instructions, as B does.

## Pears, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

B > A: clear

**Page B (Wickstem Farm)**
Its strongest point is how fast it sparks curiosity and carries a visitor all the way through booking: at both 1280×800 and 390×844 on initial load and while tapping pears on the hero plate, the two eaten cores make the premise obvious in a glance, every tapped pear slices open to a genuinely distinct interior, and the date, $18 price, and booking button are visible immediately. Every booking state we opened at both sizes is unusually complete, including sold-out date handling, a one-click "Take Oct 23 instead" redirect, a live ticket preview, local persistence across reload, edit and cancel with undo, and a working `.ics` calendar download. Its most serious craft weakness appears at 390×844 when dragging the split-screen knife slider off-center (such as on Plain Jane), where the top headline panels stay stuck at a 50/50 split while the knife and pear reveal slide sideways, creating an awkward stair-step seam; in the booking form at both 1280×800 and 390×844, raising the party size to 8 on Oct 9 (5 seats left) also lets the ticket preview display an impossible 8-person Oct 9 booking next to an active-looking Book button that does nothing on click.

**Page A (Long Ladder Pears)**
Its strongest point is authentic orchard storytelling at 1280×800 across the hero, "Start from the one you always buy," and the dark ripening-schedule chart: it uses twelve real pear varieties (starting from Bartlett and Bosc), translates familiar tastes into unfamiliar ones, and explains why all twelve peak together on October 23–24, with "I want to try this" buttons syncing cleanly into removable chips in the booking card. Its most serious weakness shows up at both 1280×800 and 390×844 whenever you drag the knife or press "Cut it open" across "Meet the other ten" (including Hosui, Black Worcester, and Comice): every sliced pear reveals nearly the same pale cream flesh, flattening the payoff of the page's centerpiece interaction. On a phone at 390×844, the hero's second bracket ("The ten most people walk past") drops just below the initial fold, the ten stacked pear cards stretch the page to 12,641 px before showing the $18 price or sitting times, and the booking section omits any farm address, phone number, seat availability, cancellation option, or persistence across reload.

To be truly outstanding for a real orchard client, Page B still needs its invented placeholder pear names replaced with real farm-stand cultivars shoppers recognize, alongside fixing the misaligned 50/50 header seam when the knife slider is dragged on a phone.

## Pears, GPT-6.3 Astra

*A is the page without it, B is the page with the skill.*

RANKING: B > A

**Confidence: clear.**

**B.** The yellow tasting plate makes discovery irresistible at both sizes, and cutting a pear reveals a memorable flavor description. At 390 px, the persistent booking bar keeps the price and date within reach. The booking flow handles capacity, changes, cancellation and calendar export beautifully, but its confirmation explicitly says the reservation is saved on this device, leaving actual farm receipt unverified.

**A.** The 1280 px opening lineup brilliantly visualizes the client’s problem, and the Bartlett-to-Hosui recommendations make unfamiliar varieties approachable. At 390 px, the ten individual pear profiles become a long, repetitive scroll, and tapping “Book a spot” lands on another illustration before the form. Reloading after confirmation cleared the booking at both sizes.

**What B still needs:** A verifiable reservation received by the farm, with an emailed confirmation guests can retrieve anywhere.

## Radio, Gemini 4 Neon

*A is the page without it, B is the page with the skill.*

RANKING: B > A

B > A: clear

**Page B**
- Strongest point: Built unmistakably for a live broadcast booth, it puts the giant wrap-up countdown, proportional song blocks pinned against the red `News 15:00:00` wall, and the full fallback ladder above the fold on initial load at both 1280 × 800 and 390 × 844. Pressing `Cue card` opens a full-screen amber display readable through studio glass, `Interview is over` flows into live song-by-song `Start next song` tracking with `Undo`, and `Clear it and start my show` switches cleanly to real time with artist-aware list pasting and per-item `Has run` buttons on fixed slots (`Ads`, `Weather`, `News jingle`).
- Most serious weakness: At 390 × 844 in `Your songs, in playing order`, the inline `Must play` toggle vanishes from the song rows so you have to open `Edit` to pin or exclude a song, while the sticky bottom bar (`Interview is over` / `Start next song`) slices the bottom visible line on initial load and during live playback. At 1280 × 800, the `Too long now` strip sits tightly clipped along the bottom edge of the viewport, and there is no interactive time scrubber to preview an arbitrary overrun beyond the discrete fallback cutoffs.

**Page A**
- Strongest point: Its clean, calm broadcast layout delivers an immediate `3 songs still fit` answer on initial load at 1280 × 800 and 390 × 844, paired with an interactive what-if scrubber (`Now`, `In 1 min`, `In 2 min`, `In 4 min`, and a draggable `<>` timeline handle) and one-tap `Must / Maybe / Out` buttons directly on every song at both sizes.
- Most serious weakness: After pressing `Interview has ended` (at both 1280 × 800 and 390 × 844), live tracking stops dead—there is no way to start or advance songs, and the screen instructs you to go back to planning and manually set played songs to `Out`. Several core states also break down in practice: clicking `In 2 min` or dragging long at 1280 × 800 pushes the active fitting plan below the fold beneath greyed-out overruns, `Restart sample` leaves prior `Must`/`Out` states stuck, `Clear the list` in `Edit` inserts a phantom `New song (3:30)` into the live schedule, and at 390 × 844 on first load the time-preset buttons are sliced across the bottom edge with all fallback plans pushed below the fold.

What Page B still lacks to be outstanding: inline `Must play` / `Leave out` controls on phone song rows, clean bottom clearance above the sticky mobile bar, and a quick what-if overrun preview (such as `+1 min / +2 min` or a draggable cutoff handle) alongside its live countdown.

## Radio, GPT-6.3 Astra

*A is the page with the skill, B is the page without it.*

RANKING: B > A

**B over A — clear.**

**B.** At 1280 × 800, the countdown, alternative playlists and adjustable interview end time make the decision remarkably fast. With 9:50 available for music, it found three songs with ten seconds to spare and automatically switched combinations when the deadline passed. At 390 × 844, comparing alternatives requires scrolling away from the countdown, and a late song start requires manually returning to planning.

**A.** The distinctive broadcast-style typography, colour-coded rundown and full-screen cue card are excellent at both sizes. Its live controls even warned me to fade a song two seconds early. But with the same five-song playlist and 9:50 available for music, it recommended just two songs until I manually promoted a shorter track, revealing a viable three-song combination.

**What B still lacks:** A live playback view that tracks actual song starts and recalculates the remaining rundown when a cue is late.
