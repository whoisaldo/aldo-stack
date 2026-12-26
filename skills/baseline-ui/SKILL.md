---
name: baseline-ui
description: Audit a screen for visual and interaction problems before shipping. Use for a UI polish pass, hierarchy check or review of a specific component.
---

# Review one screen

Start with `ui-references` if available. Identify the person, the task and the next action. Read the surrounding components and theme. Keep the project's type scale, spacing, controls and animation library unless they cause a concrete problem.

Open a realistic state at the narrowest supported width and at the primary working size. Look away and back. What draws the eye first? If it's decoration, a duplicate title or a secondary action, reduce its weight before adding anything new.

- Trace a line through the titles, text, inputs and action labels. Fix the first break in alignment. Use the space inside the active pane. Check the right edge with long real labels and numbers.
- Remove a border, container or repeated label when the grouping is already clear. Keep separation that explains selection, ownership or what moves together.
- Run the main action from empty through loading to success. Try it with a failure, retry and interruption. Preserve input and focus. Ensure a disabled action explains how to proceed where necessary.
- Test the same path by keyboard, with larger text, and with reduced motion. Check clips, overlays and the last scrollable item. Use the platform's native controls when they already solve the problem.

For an audit, return the most important issues with visible symptoms, locations and proposed changes. For an implementation, change the responsible component, repeat the path and compare matching before and after states. Label any state you could only inspect in source.
