# Interface patterns

## Apps

Trace entry, action, result, and recovery with a realistic task. Count the choices a person needs to make. Eliminate a step if the same decision can happen beside its consequence.

- **Repeated actions.** Keep row baselines and trailing controls stable. Put units in the column header on desktop. Restore them beside each value when rows stack. When many rows share one visible label, start the accessible name with those words and add the row, such as “Mark ready, table 4”. Voice control listens for the words on the button. Preserve the active filter on mutation. If the active row disappears, move focus to the next useful action or to recovery.
- **Forms.** Keep edits separate from the last saved value. Show pending feedback at the control. Prevent duplicate writes. Confirm success only on a real result. On failure, leave the input and selection intact, name the failed action, and allow retry. Keep network and local staging distinct.
- **Empty states.** For a filtered list, show a way to clear the filter. For an empty account, offer the first useful action. Preserve entered values if connectivity drops.
- **Dialogs.** Name the dialog, set initial focus, provide a visible exit, support Escape, and return focus. Try dismissing it with a draft. Ask about discarding only if the action would lose meaningful work.

[Proof](../assets/queue.html) uses an in-memory queue. [Westward](../assets/app.html) demonstrates a reversible save control. A production workflow needs its own persistence, failure handling, and authorization.

## Duo and other foldables

Use available space after safe areas and physical exclusions. A wide window alone gives no information about a hinge. Derive a split threshold from minimum readable list width, required detail width, padding, and gap. Switch on the actual container. For [Field notes](../assets/duo.html), the full viewport holds a 270 px list and a 410 px detail pane at 680 px. Recalculate for a sidebar, a different font, or longer names.

Keep selected ID, drafts keyed by ID, pending writes, and the current destination above the layout branch. Prefer one editor that stays mounted. Preserve the insertion point, focus, and scroll anchor. If a focused element disappears, move focus deliberately. A back action should reveal the selected row.

Test a draft while moving between compact, wide, short landscape, and split widths. Change items and come back. Check the keyboard and each safe area where supported. Keep primary controls away from the seam. For an installable app, check the manifest, standalone launch, icons, actual HTTPS origin, and return from background. Label geometry simulations accurately.

## Websites

On a product page, identify the question someone would ask with the object in their hands. In [Pocket 35](../assets/camera.html), the first question is how each finish looks. The second is what the lens does. Keep the camera still while the paint changes so the finishes are easy to compare. Move closer for the aperture controls and pair each setting with a situation where it helps. Leave measurements in a separate, scannable list.

When a choice changes several things, give it one source of truth. In [Rind](../assets/rind.html), the selected flavor supplies the label, art colors, tasting note and ingredient dialog. Check both ends of a carousel and open the dialog after cycling back to the first option.

When the experience is the product, keep comparisons stable. In [Pinefall](../assets/pinefall.html), the mountains and cabin stay in place as the light changes. A labeled time button keeps the view understandable without motion or color. Recompose the scene for narrow screens so the cabin stays in view.

Use the first screen to answer what someone can get and show the closest evidence. Give the visitor one meaningful action. Let the next section answer their next question. Decide the fold from content. A full-height scene is useful when it preserves the composition and the action stays reachable.

In [Airletter](../assets/sky.html), the words someone types fold into the plane that carries them. The dialog keeps the draft on close. A denied clipboard request leaves selectable text. In [Overprint](../assets/print.html), a color change updates the actual poster and an accessible color description. For another business, replace the demonstration with its real decision, such as comparing two crops of a photo or choosing a binding for a book.

Use motion to connect cause and effect. A press can take 120 ms and a change of state about 160 ms. Keep repeat actions immediate. For timed demonstrations, tie progress and content to one clock, pause offscreen, and let manual selection persist. Test interruption, replay, and reduced motion.
