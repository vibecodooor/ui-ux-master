# Motion with a reason

Write one sentence per change. A click on a smaller aperture closes the blades, stops at the selected radius and leaves the caption and buttons in place. If removing a movement improves comprehension, remove it.

Move the object. Hold the words. A headline that grows bolder with the speed of a fan is wider at every step, so it looks like a mistake and pulls the eye away from the fan. Show the change in the thing itself, and put its value in a number with tabular figures. Type may change with a control only when type is the product, such as in a font tester.

| Trigger | Initial timing | Exit or interruption |
| --- | --- | --- |
| Touch or key press | 80–140 ms, ease-out | Release follows the finger. Keep focus still. |
| Filter or edit | 140–220 ms, ease-out | Commit data immediately. Retarget the painted position. |
| Object demonstration | 300–500 ms, fast departure and gentle stop | Start a new change at the current pose. |
| Atmosphere | 600–1000 ms, ease-in-out | Fade only the scenery. Keep text legible between endpoints. |
| Continuous motion | One slow cycle before deciding to repeat | Pause offscreen, when hidden and on request. |

## Pick one owner per property

Use CSS for transitions that can reverse, Web Animations for a cancelable sequence, and requestAnimationFrame for a simulation. In a GSAP project create one paused timeline per story, place entrances at named labels, set progress from a single clock and revert the context on unmount. Avoid a dependency for a two-state toggle.

Keep layout on an outer box, pointer tilt on its child and ambient motion on the artwork. Use transform and opacity where they fit. Animate a small SVG attribute when its actual geometry is the subject. Write a button's label only when it changes. Safari drops a press when the text under it is replaced in the meantime, so a Pause button that is rewritten in every frame never pauses. Profile full-screen blurs, huge painted canvases and gratuitous compositing layers on the target device.

When interrupting an animation, read the current computed transform, cancel the previous effect, apply the new settled style, then animate from the sampled value to the new one. Guard completion callbacks against stale selections. Time every step from the timestamp that requestAnimationFrame passes in. In an input handler, start from document.timeline.currentTime. performance.now() is already later than the coming frame, so a steady drag keeps restarting the move and the picture falls behind the finger. Never hold a working control hostage to an entrance.

For springs integrate elapsed seconds, cap long tab gaps, and settle at a displacement and velocity threshold. A critically damped spring suits a dragged control. Reserve overshoot for a playful object. Never overshoot a progress value. Derive scroll progress from the section's visible travel and clamp to 0–1. Use a view timeline only with a complete static fallback. Leave scrolling native.

## Verify the middle

Exercise A → B → C inside the first transition. Sample the starting, middle and final frames at fixed viewport and scale. Look for an unreadable crossfade, detached shadow, stuck pointer, shifted control or duplicate motion. Toggle prefers-reduced-motion during playback. Stop timers and render the selected state immediately. Repeat with keyboard and touch. See [the lens](../assets/camera.html), [citrus packaging](../assets/rind.html) and [time of day](../assets/pinefall.html).
