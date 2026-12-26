---
name: iphone-duo
description: Design, implement or critique iPhone Duo and foldable iPhone interfaces. Use for the cover and inner display, vertical bars, fold-safe controls, side-by-side content, keyboard and fold transitions in SwiftUI, UIKit, Expo, React Native or mobile web. Applies to visual polish as well as layout bugs.
---

# Design for iPhone Duo

Start with `ui-references` when available. Reuse its evidence. Prefer current on-device examples of the exact interaction. Keep private comparisons out of product code. Apple's App Resizability scan can help with migration. It leaves the following design choices to you.

## Make a decision before changing a screen

Inspect the actual screen, its container, and the code that owns selection, insets, focus and scrolling. Pick the task the person should be able to continue mid-fold. Read [the screen patterns](references/screens.md) and choose what opening the phone buys them.

- **One focused task** gets a readable, bounded column and room around it. A blank prompt needs no invented sidebar.
- **Repeated selection** keeps the source list alongside the selected item when both fit. Narrowing returns to the active item with a path back to the same row.
- **Two things used together** keep the working object and its live result visible together. Pick which occupies the compact view and how the other opens there. Preserve the user's current focus.
- **Visual or media content** can use the whole surface. Keep interaction within reach and critical detail clear of obstructions.

In one sentence identify the gain, the control that moves, the thing that stays put and what yields under pressure. For a review, point to the first broken state and propose the smallest correction. For a build, implement it and inspect the result.

## Compose the screen

1. Start from the current pane's bounds, asymmetric safe areas, actual bar edge and active reserved regions. Center readable content in its usable area. A full-bleed background and an inset foreground can coexist. Count each inset once.
2. Give system containers real destinations and labeled actions. Keep Back or Close, the current task and persistent destinations distinct. Let the system position and compress them. Keep text fields and wide controls horizontal. Never draw a status stack, Dynamic Island, hinge, or imitation system rail into the app.
3. Remove redundant chrome. A control in the sidebar belongs to that column. A composer belongs to the detail. When bars sit beside content, their height doesn't stack under it. Check the usable last row, even while typing.
4. Preserve a single navigation and task state through resize. Keep selection, draft, caret, focused item, scroll anchor, presented object and in-flight work stable. A fold alone must never submit, cancel, refetch or reset a task.
5. For code, read [implementation by stack](references/implementation.md). Use current project APIs and deployment targets. Never infer a physical pose from a screenshot ratio or a device name.

## Prove the improvement

Follow the relevant paths in [the test guide](references/testing.md). Compare the actual screen to the reference at rest, under input pressure and after a round trip. For measured layouts, [check the frames](scripts/check_layout.py) to catch off-center content, lost bottom space and collisions. For an editor, [check the fold trace](scripts/check_fold.py) for lost state or an unexpected send, even if the screen looks right once it settles. Fix visible failures and rerun. A build, a mock, and a simulator run answer different questions.

Report what became easier when open, what stayed reachable when closed, and which states were exercised. Include private evidence paths and name missing checks. For a design-only task, give the expected behavior and uncertainties without claiming a device run.
