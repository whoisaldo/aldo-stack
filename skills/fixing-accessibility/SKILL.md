---
name: fixing-accessibility
description: Diagnose and fix web accessibility problems with keyboard navigation, focus, labels, screen readers, zoom, motion or contrast. Use for an accessibility audit or a specific barrier.
---

# Remove the barrier

Start with the task someone cannot finish. Inspect the actual control, rendered accessibility tree and surrounding focus order. Run the project's existing checks. Keep an audit read-only unless a fix was requested.

## Follow the input

- Set the pointer aside. Tab forward and backward, activate the control, complete the task and return. Focus must stay visible above sticky regions. Preserve a logical order when content reflows.
- Inspect the control's role, accessible name, value and state. Prefer native buttons, links, labels and form fields. Give repeated icon actions names that distinguish the object they affect. Keep the visible label in the accessible name.
- Open a dialog, reach the last action, dismiss it, then reopen it. Scope focus and background interaction to the modal. Return focus to the trigger, or a sensible successor if the trigger was removed. Use existing accessible primitives for compound controls.
- Submit an invalid form. Identify each error in text and associate it with the relevant field. Retain other values. Announce important asynchronous outcomes once. Avoid announcing every token in streamed content.
- Enlarge the text and viewport zoom. Try wrapping labels, long content and a narrow layout. Check focus indicators, control contrast, non-color cues, image alternatives and captions. Test reduced motion when movement conveys state.

Fix the responsible component. Repeat the original sequence, then exercise one neighboring case. Add a regression test for the observable role, name, focus change or error. Keep the test independent of DOM wrappers.

Report the barrier, the affected path, the fix or recommendation and the evidence. Distinguish automated checks, keyboard testing and an actual assistive technology run. Avoid blanket conformance claims.
