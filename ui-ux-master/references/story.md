# A product people can try

Start with one object, a decision, a visible result and a next step. In a recording editor that might be a voice memo, trimming a pause, a shorter waveform and an undo action. Build that slice with real controls and fictional data. Keep the visitor's work when the frame changes size.

## Compose across sections

1. Establish the silhouette. Leave quiet space behind live text. Anchor scenery to edges and keep a foreground object independent of its background. Give the same object a job in the second scene.
2. Let the visitor act. On pointerdown record the starting value and capture the pointer. Resolve movement in local coordinates. Clamp the value. Let vertical scrolling through with touch-action: pan-y for horizontal drag. Release on up, cancel and lost capture. Put `user-select: none` on the labels around it, because a drag that starts beside the handle selects their text. Supply a native range or buttons for a keyboard and a single-tap path. Reflect the value in words.
3. Reveal the consequence at the point of action. Illustrate what changed with a mask, swept ink, rotated aperture, connected line or reply. Keep the same data in the wide and close views. Use seeded scenery for stable comparisons. Keep an editor's export independent of preview animation.
4. Let the person inspect or repeat. Keep manual selection until explicit resume. For a tour, model each shot as a duration, caption and render function. Derive the frame, progress and accessible current step from elapsed time. Seek by setting elapsed, never by starting a second timer. Accumulate only while visible, playing and permitted by motion preferences. Reset to the first step on replay.

Use [Overprint](../assets/print.html) for a manual or timed demonstration, [Rind](../assets/rind.html) for separate gesture and object layers and [Airletter](../assets/sky.html) for a working message. In a device story, use the same draft across phone and desktop and adapt content at the narrowest posture. Pause device playback when the section leaves view. For scroll-linked scenes, let a visitor skip to the result. Avoid hijacking wheel events.

Inspect touch cancellation, a key press halfway through playback, hidden tab, re-entry and reduced motion. A static image should still convey the outcome. A trailer can cut between views. It should show only interactions available on the page.
