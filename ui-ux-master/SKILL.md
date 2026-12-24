---
name: ui-ux-master
description: Design and build original, precisely finished apps, adaptive Duo and foldable interfaces, websites, social posts, posters, and information graphics. Use for art direction, design systems, advanced CSS, animation, interactive storytelling, UI/UX critique, pixel-perfect audits, visual regression or a cohesive visual family across formats. For copy-only tasks, use the requested writing workflow.
---

# UI/UX Master

Make the first view recognizably about this product. Make the next action obvious. Take the work through a rendered correction pass.

## Route the brief

Start with the task and finish with the rendered result. Open only the relevant guides. All paths resolve from this skill. No other skill is required.

| Decision | Guide | Bring back |
| --- | --- | --- |
| What should the eye find first? | [Design direction](references/system.md) | Two compositions, one chosen hierarchy and tokens |
| Which layout rules does this project follow? | [Layout standards](references/standards.md) | One authority, one declared scale and a written specification |
| What must stay aligned as content changes? | [CSS](references/css.md) | Responsive component contracts and state rules |
| What changes and when? | [Motion](references/motion.md) | Trigger, timing, interruption and still state |
| Is light, material or space part of the product? | [Real light and material](references/light.md) | One lit scene that rests, falls back and keeps its text readable |
| How can a visitor try the product? | [Interactive storytelling](references/story.md) | A working scene with a result and replay |
| Is something printed, made or handled? | [Ink and paper](references/print.md) | Material you can almost touch and a quiet interface around it |
| What happens after the action? | [Product UX](references/interaction.md) | Complete flow including recovery |
| What survives a change of posture? | [Mobile and foldables](references/mobile.md) | Preserved selection, input and focus |
| What travels across formats? | [Graphics](references/graphics.md) | Editable art and composed exports |
| How precisely does it fit? | [Pixel audit](references/finish.md) | Rendered evidence, fixes and retest |
| What weakens the result? | [Critique](references/critique.md) | Specific revisions in priority order |

For a new website read direction, standards, CSS and product UX. Add motion and story when a demonstration, illustration or animation is part of the task. Add light when a product should look real. For an audit, inspect the existing design before proposing changes. For an app, establish the task and state map first. Keep the primary action keyboard reachable with a visible focus ring and at least a 44 × 44 CSS px touch area. For all interactive work, check the selected state, interruption and reduced motion. Before delivering any design, apply critique and the pixel audit.

## Set the direction

1. Read the brief, existing design files, components, tokens, and actual task flow. Respect the project's language, accessibility needs, and recognizable features. Scope a small polish request to the affected parts.
2. Identify what the person needs to see, decide, or do first. Write down what success looks like after one action. For a graphic, specify what someone should remember at thumbnail size.
3. For sample content, use fictional, location-neutral details. Never seed examples with personal context, inferred locations, account names, machine paths, private files, or unrelated work. Use supplied identity details only when explicitly intended for this output. Keep sample figures separate from factual claims.
4. For an open brief, sketch two different compositions using the same content. Change the focal point, reading path, or interaction. Choose the one that best expresses the subject and supports the task. Recoloring a template counts as one composition. Keep exploration internal unless options are requested.
5. Declare one spacing scale and one set of text sizes before the first component. A request to look “premium” or “clean” becomes these numbers. Use [layout standards](references/standards.md) to pick the authority. The type holds in every state. A choice changes the thing it controls. The headline, the labels and the controls keep their size, weight and place.
6. Plan every section before you polish the first. For a product, write one line per section saying what it shows that the last one did not. Closer, opened up, in use, from behind. For a tool, list everything that is running or due now, each with its button, and fit that list into the first screen at 390 × 844 and at 1280 × 720. A picture gets the room that is left. The largest number is the next one the person can still act on. Then give each state its own mark. A strong first screen above a long table is half a page.
7. Give one detail a clear job. A trail profile explains the climb. A stone someone turned by hand marks their note in a list. Ask what would break if you swapped in a different product name. If the screen would still fit any business, revise the main idea.

## Choose a working example

Open [the interactive collection](Gallery.html) or read the closest source. The examples use synthetic data, local interactions, and English copy. Carry the technique into the target product's own visual language. Choose the output language from its brief.

| Task | Editable source | Decision to study |
| --- | --- | --- |
| Drink collection | [Rind](assets/rind.html) | Carry the selected flavor through the artwork, description and ingredient list. |
| Product page | [Pocket 35](assets/camera.html) | Let one camera move carry the page from the product into its lens, then let a sample photo prove what each aperture does. |
| Cabin retreat | [Pinefall](assets/pinefall.html) | Hold the view still and let visitors move the sun through a whole day. |
| Phone app | [Westward](assets/app.html) | Drive the map, the light and the numbers from one position on the trail, then offer one reversible action. |
| Product with one central action | [Airletter](assets/sky.html) | Turn what the visitor typed into the object that flies away. |
| Workshop or craft | [Overprint](assets/print.html) | Put the tool in the visitor's hand. The picture exists only where both inks meet. |
| Duo or foldable | [Field notes](assets/duo.html) | Share selection and drafts between list and detail as space changes. |
| Desktop workflow | [Proof](assets/queue.html) | Keep the table fast and plain. Put the one rich picture beside it, where it helps the decision. |
| Product in real light | [Vesper](assets/lamp.html) | Let one light shape the lamp, the page and the glass, print the headline where it falls, and let the visitor move it. |
| Social post | [After Hours](assets/post.html) | Let one colored light draw the subject and keep the event details readable. |
| Data graphic | [The Lake Loop](assets/chart.html) | Draw the data line exactly, then build the picture up to it. State units and exaggeration on the graphic. |

Use [the system guide](references/system.md) for type, color, component states, spacing, and distinct art directions. [Shared CSS](assets/system.css) provides editable semantic defaults. Map roles to existing tokens in established products. For a new design system, deliver usable tokens, component behavior, examples, and checks together.

- For apps and sites, open [interaction patterns](references/interaction.md). Use native controls on native platforms.
- For posts, graphics, or a campaign across formats, open [composition and export](references/graphics.md).
- For a worked brief or a way to exercise this skill, open [practice briefs](references/briefs.md).

## Finish the work

Build the requested artifact in the target stack. Keep artwork, copy, and data editable. Strip copy that explains visible controls. Keep essential context, consequences, consent, units, and recovery. Stay inside the requested scope for deployment and publication.

Run [the finish pass](references/finish.md) on the rendered result. Inspect the first view, the hardest real state, and the smallest intended size. Correct visible defects and render again. For web, run [the browser audit](scripts/audit.py) when the environment permits, or use the [layout probe](scripts/inspect.js) in the approved browser. Add `--states` to try every choice on the page, because most faults hide behind the first click. Add `--spacing` or run [the spacing view](scripts/spacing.js) to see every gap. Inspect screenshots at actual size. Correct and repeat. If rendering is unavailable, state that explicitly. A clean report alone cannot judge composition.

Return the artifact, the checks actually run, and material limits. Distinguish live behavior, a local prototype, and a static image. Describe exact observations when asked for pixel-perfect work. Avoid promising perfection across untested devices.
