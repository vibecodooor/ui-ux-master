# Mobile and foldables

Write the state that must survive before drawing the panes. For [Field notes](../assets/duo.html) it is the selected specimen, unsaved text, caret and focus. In a checkout add the step and validation. Keep one data owner. Move the frame around the editor instead of remounting it.

| Surface | Primary path | Failure to exercise |
| --- | --- | --- |
| Narrow phone | List → detail → back to the same selection | Rotate with a draft and software keyboard open. |
| Wide continuous screen | Stable navigation and fluid detail | Split the window until one pane no longer fits. |
| Dual screen | Give each segment a complete job | No text, primary action or drag handle under the hinge. |
| Tabletop | Put the preview above controls | Confirm the keyboard leaves the active control reachable. |

Derive the split from two minimum useful pane widths and clearance. Prefer platform window and fold information. On web, use viewport segment features only if supported and fall back to a normal responsive layout. A wide viewport alone does not establish a hinge. Keep safe-area insets in the outer shell and apply them once. Use minmax(0, 1fr) for shrinkable columns.

If a short tab list hides whole choices on a phone, use a compact picker with the current position and total, or expose a clear scroll cue. Verify that every choice can be found before swiping.

On collapse, show the pane containing the user's current work. Return focus to the selected item on Back. Avoid duplicate controls in the accessibility tree. Restore the insertion range only when the field was active. Preserve scroll per pane. Test a long translation and text enlargement. Keep controls at least 44 CSS px for touch by default, 44 pt on iOS and 48 dp on Android. The [layout standards](standards.md) list pane counts per window width and the clearance between targets.

Exercise closed → open → closed while entering a sentence. Check the same field, selection, text, next action, pending request and error. Verify compact landscape, split view and keyboard dismissal. Report viewport simulation separately from hardware evidence.
