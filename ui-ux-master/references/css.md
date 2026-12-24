# CSS for a real component

Start with the hardest pair of states. Put the longest label next to the shortest value. Put an error next to an open control. Decide which edge stays still when the string doubles. Implement intrinsic sizing before adding a breakpoint.

## Layout contract

A row can have a flexible label, a price and a trailing action. The component knows its available width even in a sidebar. Use a container on the parent. Keep the DOM in reading order. Give a narrow slot a usable single-column fallback.

```css
@layer components {
  .order { container: order / inline-size }
  .line {
    display: grid;
    grid-template-columns: minmax(0, 1fr) max-content auto;
    align-items: baseline;
    gap: .75rem 1rem;
    padding-block: 1rem;
    border-block-end: 1px solid var(--line);
  }
  .line > * { min-inline-size: 0; overflow-wrap: anywhere }
  .total { font-variant-numeric: tabular-nums; justify-self: end }
  @container order (width < 24rem) {
    .line { grid-template-columns: minmax(0, 1fr) auto }
    .line button { grid-column: 1 / -1; min-block-size: 44px }
  }
}
```

Derive that threshold by shrinking the component with real content. Reserve one shared trailing column across rows using subgrid where available. Let secondary data wrap before it pushes a control outside the window. Keep intentional wide tables in their own labeled scroll region. Check both text directions. Avoid using body overflow clipping to hide sizing errors.

Take padding, margins and gaps from the declared [spacing scale](standards.md). Step them down at a breakpoint. Reserve clamp() for display type and full-screen scenes.

## Type, density and theme

- Load the intended weights. Wait for document.fonts.ready and check actual glyph coverage. Match ascent, descent and x-height when swapping fonts. A heavier weight is also wider, so a selected label that turns bold pushes its neighbors. Mark the choice with a fill, a ring or a color, and keep the weight. Start with clamp(2.5rem, 1.8rem + 4vw, 6rem) for display type. Check a short line, a long word and text scaling before setting final tracking.
- Use logical padding and a shared content width. Use svh when a hero must fit with browser bars visible, dvh when a sheet must resize. Use min-height for content that can wrap. Set aspect-ratio or intrinsic dimensions on media before it loads.
- Put reset, tokens, component rules and overrides in a declared layer order if the project uses layers. Unlayered author CSS outranks normal layered rules. Inspect the cascade before adding specificity. Keep shadows, backdrop effects and transforms out of ancestors of fixed overlays. Use a native dialog for modal behavior.
- Map foreground, surface, border and focus in pairs per theme. Reserve width for a spinner. Hover only on hover-capable pointers. Press should move ink without moving the hit box. Give disabled controls a distinguishable appearance and expose why a task is unavailable in context. Label invalid fields and connect errors with aria-describedby.
- Mark genuinely shared edges with data-rail="price" or data-rail-end="total". A separate repeated group may use data-gap="actions" on its parent. Only tag gaps intended to be equal. Use data-baseline on siblings in the same row for a text baseline check.

Run [the audit](finish.md) at the failure width, its neighbors, phone and wide sizes. Check keyboard focus, a sticky edge, the disabled state and the transition between themes. A media query cannot repair a missing hierarchy.
