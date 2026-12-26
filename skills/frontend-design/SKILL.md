---
name: frontend-design
description: Build or redesign a working web interface, from the main interaction to its visual details and responsive states. Use for web apps, components, product pages and landing pages.
license: See LICENSE.txt
---

# Design the working screen

Start from the product's own UI and the user's current examples. Use `ui-references` if available. Read the component that owns the interaction and the surrounding layout. Preserve existing conventions that make the screen feel like part of the product.

## Decide what the screen should make easy

Describe the main task in a verb and a noun. Choose the most demanding piece of realistic content. Give it space before adding chrome.

| Task | Lead with | Stress case |
| --- | --- | --- |
| Review a change | The actual diff and the decision near it | A long filename, a wide line and a pending review |
| Browse a collection | Legible identifiers, useful previews and a visible selection | Two almost identical entries at large type |
| Write while viewing a result | The editor, the result and a clear connection between them | Unsaved text when the result needs the entire width |
| Explain a product | A specific promise and a real example of the product doing it | A small screen where the example loses its meaning |

Adapt the example to the actual job. If a second pane does useful work, identify the minimum space each pane needs. When they no longer fit, keep the active task in view and make the other reachable in one action. Preserve focus and selection through the change.

## Build one complete interaction

1. Choose a hierarchy that works with real content. Set the reading measure, type scale, gutters and density. Use the same alignment for related content and actions. Give repeated rows a predictable rhythm. Let a section share one surface when the contents belong together.
2. Choose one distinctive detail grounded in the subject. A revision timeline can visibly line up with its diff. A type foundry can let the visitor edit the specimen. Keep unrelated controls quiet. Match the existing brand or derive the palette from the actual material.
3. Implement the working path in the project's stack. Connect existing data and actions. Use explicit fixtures for a prototype. Check loading, empty, success, error and retry where relevant. Never imply a mocked action completed a real operation.
4. Design the change between states. Keep a recognizable object in place, give immediate feedback, and define where focus lands. Let a second action cancel or supersede the first. Support keyboard, touch and reduced motion.
5. Open the result at a narrow width, at the layout transition and on a large screen. Try the worst content and the main action. Compare with the intended reference. Fix visible mismatches and repeat. Use `baseline-ui` for a separate polish pass if available.

Return the working result, checks and remaining gaps. A screenshot can demonstrate composition. A completed interaction demonstrates behavior.
