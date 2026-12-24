# Layout standards

Read this when a project needs a design specification, or when an existing screen feels uneven and nobody can say why. Six public systems have already settled most of these decisions. Choose one as the authority. Borrow a method from another only where the first is silent.

## Choose one authority

An existing product's own system comes first. For new work, go by where people will use it.

| Building | Authority | Take | Leave |
| --- | --- | --- | --- |
| iPhone, iPad or Mac app | [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/layout) | Text styles, size classes, control sizes, safe areas | Apple publishes no general spacing scale. Bring the one below. |
| Android or adaptive app | [Material 3](https://m3.material.io/foundations/layout/breakpoints) | Window breakpoints, pane counts, margins | Its component shapes, unless the product is a Material app |
| Microsoft 365 or Windows companion | [Fluent 2](https://fluent2.microsoft.design/layout) | 4 px ramp, 12 columns | The 6 and 10 px steps, unless you use Fluent components |
| Dense data and operations | [Carbon](https://carbondesignsystem.com/elements/spacing/overview/) | Spacing tokens, 2x grid, stepping down at breakpoints | 16 columns for a page with three things on it |
| Collaborative work tool | [Atlassian](https://atlassian.design/foundations/spacing) | Spacing ranges by component size | Negative tokens as a first resort |
| Admin forms and tables | [Ant Design](https://ant.design/docs/spec/layout) | 24 columns, gutters of 16 + 8n | 24 columns on a marketing page |
| A brand's own site | The scale below | One gutter, one section step | Any system's look |

Use the method and keep the product's own identity. A camera shop on a Carbon grid should still look like the camera shop.

## One spacing scale

Carbon, Atlassian and Fluent publish different scales. Nine steps appear in all three: 2, 4, 8, 12, 16, 24, 32, 40 and 48. Carbon and Atlassian also share 64 and 80. Start there and declare it, so a script can hold you to it.

```css
:root {
  --spacing-scale: 0 2 4 8 12 16 24 32 40 48 64 80 96 128;
  --type-scale: 14 16 20 24 32 40;
}
```

| Distance between | Use |
| --- | --- |
| Parts of one control, such as an icon and its label | 4 to 8 |
| Items in a group, padding in a control | 8 to 16 |
| Groups in a panel, a heading and its content | 24 to 32 |
| Sections of a page | 40 to 96 |

- Nearer means related. The gap inside a group stays smaller than the gap around it.
- Step spacing down one or two sizes at a breakpoint. Keep fluid functions for display type and full-screen scenes.
- Write a derived distance as the sum that produced it. `calc(42px + 16px)` says thumbnail plus gap. `58px` says nothing.
- Correct optics with `translate` or `inset`. Spacing properties then carry only the system, and a nudge stays visible as a nudge.
- Never merge two scales. A 10 px gap from one system beside a 12 px gap from another reads as a mistake.

## Breakpoints and panes

Five of the six publish breakpoints and no two sets match. Apple publishes size classes without widths. So no single number is a law. Let a component change where its own content stops fitting. Use Material's widths to decide how many panes a window can carry.

| Window | Panes | Margin |
| --- | --- | --- |
| Under 600 | 1 | 16 |
| 600 to 839 | 1, or 2 with little in them | 24 |
| 840 to 1199 | 2, or 1 dense pane | 24 |
| 1200 to 1599 | 2, or 1 dense pane | 24 |
| 1600 and up | 2 or 3 | 24 |

The margins are Material's, in dp. A marketing page can take a wider gutter from the scale.

## Controls

| Platform | Default | Smallest | Between targets |
| --- | --- | --- | --- |
| iOS and iPadOS | 44 pt | 28 pt | About 12 pt around a control with a visible edge, 24 pt without |
| macOS | 28 pt | 20 pt | Same guidance |
| Android | 48 dp | Keep the 48 dp target around a smaller icon | 8 dp |
| Touch web | 44 px | Review anything smaller | 8 px |

Body text starts at 17 pt on iOS with 11 pt as the floor, and 13 pt on macOS with 10 pt as the floor. Let people enlarge text by at least 200 percent.

## Write the specification, then hold it

Before the first component, write one page the next person can follow: authority and why, spacing scale, type scale, gutter per width, breakpoints with the content that caused each, control sizes, and the exceptions you allow. Save it beside the tokens.

Then check the build. The [audit](finish.md) reads authored lengths from your CSS and reports any that miss the declared scale. Without a declared scale it lists what the page uses, which is the quickest way to see why an older screen feels off.

```sh
python3 scripts/audit.py http://localhost:3000 --out checks/spacing --spacing
```

We measured the examples in this folder in a browser at two window sizes. Before they had a scale, ten careful designs used 42 different gaps and 37 text sizes up to 40 px, 14.72 and 15.04 px included. The eleven here use 18 and 9. Ten of those gaps are steps of the scale. The rest place things inside full-screen scenes.
