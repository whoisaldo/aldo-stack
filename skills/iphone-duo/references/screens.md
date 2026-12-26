# What should change when the phone opens?

These patterns reflect device captures and product updates reviewed in December 2026. Use current examples from the target app. Match the device, task and input state before treating a difference as a regression. Keep private content out of fixtures and public reports.

## Focused home → typing → history

**Rest.** Give the opening prompt, optional suggestion and composer a common visual axis within the space beside the controls. Leave breathing room between the lightweight introduction and the bottom input. A suggestion can have a tighter width than the composer. Keep the composer near the lower edge, level with the neighboring destination group when appropriate. Use the product's typography and materials. Reserve emphasis for the selected destination or primary action. Skip redundant titles, stacked cards and extra top and bottom bars.

**Open flat.** Keep the calm single surface when there is no useful second task. Cap line length independently from input width. A navigation reveal can move to the far side when it controls that side. Keep a frequent task action near the thumb. Check the actual attachment point for the menu. Avoid leaving a phone-sized slab floating inside the wider display.

**Typing.** Keep the same editor alive. Raise it with the keyboard, let it grow upward to a limit and scroll internally after that. Reveal input-specific options as a second row when needed. Retire optional suggestions first, compress low-priority navigation, then simplify secondary input controls. Keep the current text, submit or stop, and a way out reachable. Check dictation, attachments, multiline text and interactive dismissal. An accessory stays with the keyboard.

**History.** Give the list the primary area. The reveal action can become Close at the same position. Give New a clear priority. Keep Search and Settings subordinate. Restore the old draft and reading position when dismissed. On a wider screen, pin history only when switching between items is part of the task.

## Browse → open an item → switch items

| State | Composition | Failure to catch |
| --- | --- | --- |
| Compact list | Align a distinctive leading mark, title, one useful preview and trailing metadata. Put New and Search in reach. Let previews yield before names. | Metadata under the side controls, a dead header strip, or every row wrapped in a card |
| Compact detail | Replace list actions with Back and item actions. Center identity in the readable column. A floating title needs a legible scroll edge. | Two Back buttons, list commands still visible, or first lines permanently under the title |
| Wide with no selection | Narrow source list with its own controls. Give detail a quiet cue to choose an item. | Opening the first item without intent, duplicate lists or a fake dashboard |
| Wide with selection | Keep the row selected. Divide source and detail with a subtle surface change or separator. Scope search to source and input to detail. | Search affects the wrong pane, two sets of global actions, or the active editor disappears on collapse |

Fit the list to real long labels and the detail to its minimum usable content at the current type size. If either fails, collapse the list or move the secondary task into a sheet. Keep the selected item in view. A flat display can favor the detail. When a fold is active, respect the actual division even if the columns need to become more equal.

## Work → inspect a result → resume

Open a preview, document, diff or live output beside the originating task when that saves a round trip. Keep it keyed to its source. Preserve its own scroll position and dismiss it back to that source. When narrowing, show the surface the person was using and retain a route to its partner. Prefer a sheet for occasional actions. Keep one navigation history across these presentations. Detach inactive native toolbars and hit targets, including invisible ones.

For a running response, place status at the point where the result will appear. Give Stop a stable position inside the input group. Follow new output only while the reader is already at the end. Preserve the visible message and relative offset if they scroll back. A network delay, a fold and a second tap must not create two requests.

## Other shapes of work

- A photo, map or drawing may span the display. Keep anchored tools and their subjects together. A grid can change its gutters or column count around the fold without opening a dead stripe through the whole app.
- A video, call or monitoring view can use a stable tabletop pose for output above and controls below. Offer the same controls in one flat pane. A tent or stand still needs a usable visible surface.
- A form usually benefits from a readable measure and persistent validation. Pair it with a live preview only if the preview changes the next decision.

## Use measurements to diagnose, never to size

In two matching cover captures the input occupied about 74% of the image width at rest and while typing. Its center stayed at about 42% of the full width. In the wide capture the input was still about 73% wide, its center moved to about 46%, and the suggestion used only about half the image width. A different wide list used roughly one third for browsing. These are observations from particular frames. They show why neither screen center nor a fixed half split is a universal anchor.

For a proposed layout, find the actual usable left and right edges of the **owning pane** after reservations. Compare the center of the task to their midpoint. If it feels shifted, check for a full-screen center constraint, duplicated padding, or a stale coordinate space before changing the margin. If a vertical gap opens below the input, check whether a side tab group was counted as a bottom bar. Compare input and adjacent controls at the same baseline, then test again with the keyboard.
