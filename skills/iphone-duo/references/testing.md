# Validate the task, including transitions

Use the project's supported test path. Check the selected toolchain with `xcodebuild -version`, `xcrun --sdk iphonesimulator --show-sdk-version` and `xcrun simctl list devices available`. If needed, set `DEVELOPER_DIR` for this command only. Use a dedicated simulator and explicit UDID. Change poses with [Device Hub](https://developer.apple.com/documentation/xcode/interacting-with-your-app-in-device-hub) or a verified project harness. Check the installed tool's help before assuming a fold command exists. Never substitute a resized phone screenshot for a physical pose.

Use fixtures with believable long text and a nonempty draft, no private messages. For each important state, capture a private screen and inspect it alongside the matching reference. With a simulator use `xcrun simctl io "$UDID" screenshot "$PRIVATE_DIR/cover.png"` after confirming the display is active. Keep the test data, type size, selected item and appearance constant across the comparison.

## Try to break the result

| Path | What to check |
| --- | --- |
| Cover list → item → back | Names and metadata clear the bar. One Back returns to the same visible row. Search stays scoped to the list. |
| Cover home → focus → multiline → dismiss | Caret and primary action stay visible. Suggestions yield. No duplicated keyboard gap. At rest the last row can clear the composer. |
| Select a later item → type → open flat → close | Same object, cursor, scroll anchor and unsent text. Opening gives context or improves the working area. Narrowing preserves the active pane. No request repeats. |
| Open → book → flat → tabletop | Fixed targets and menu sources clear active divisions and occlusions. Flat recovers the space. Output stays legible and controls reachable. |
| Rotate inside → Split View on either side → resize | Bar can move left or disappear. Recompute title center, menus, toasts and bottom alignment per pane. Verify the sidebar's own search bar clears its last row without padding detail. |
| Open a sheet or result → change width → dismiss | Remain on the same object. Close stays available. Focus returns to the invoking item. Inactive panes have no hit targets or announcements. |
| Rapidly reverse navigation or a fold during loading, then retry | No flashing placeholder, duplicate editor, lost action or stale result. A reader above the bottom stays on the same passage. |

Run the key transition at normal speed, reverse it before it settles and repeat with Reduce Motion. Use a recording or live interaction for timing. Check large Dynamic Type, VoiceOver order and names, RTL, Reduce Transparency, a crowded status area and a conventional supported iPhone. Use a real device for physical reach and any accessibility behavior the current simulator cannot expose. Report untested states explicitly.

## Check an editing round trip

From the skill folder run `python3 scripts/check_fold.py examples/fold.json` to try a synthetic passing case. Change the middle observation's `draft` to an empty string in a temporary copy. The check must flag the middle step even if the draft reappears on return.

For a real test, capture this array from your app's UI test or debug instrumentation using disposable text. Start with a nonempty draft, a caret in the middle and a scrolled conversation. Open and close without typing, scrolling or tapping Send. Sample each surface, including any intermediate states you can observe.

- `surface` identifies the cover or inner display. `item` and `anchor` identify the active conversation and the row the reader is following. Use stable IDs across widths.
- `draft` is the editor value. `caret` is a collapsed selection offset in a consistent unit. `sends` counts submission attempts across the entire test, including retries. Keep the counter outside the view being tested.
- Run the checker with the captured file instead of the example. Exit 0 means the supplied observations agree, 1 reports changed fields without printing their contents and 2 means invalid or incomplete input. A passing fixture proves only the comparison. Inspect reachability, focus and any movement between samples separately.

## Optional measured checks

Use this for a custom component, an alignment dispute or a regression. Run `python3 scripts/check_layout.py cover.json typing.json` from the skill directory. Supply one pane and state per file, in **one coordinate space and unit**. Use measured frames from the view hierarchy, a UI test or manual screenshot inspection. The script cannot infer a safe area or hit target from a picture.

Synthetic input for a centered composer and a submit button near a division follows. Rectangles are `[x, y, width, height]`.

```json
{
  "usable": [20, 10, 340, 490],
  "controls": {"input": [40, 430, 300, 56], "send": [288, 436, 44, 44]},
  "avoid": {"keyboard": [0, 500, 440, 320], "curve": [355, 0, 30, 820]},
  "centered": ["input"],
  "bottom": {"input": 486},
  "tolerance": 1
}
```

- `usable` is the intended region after layout. Derive it independently of the measured component. Check one side of a fold at a time when centering within that side.
- `controls` contains frames that must be fully visible. Use hit rectangles when testing taps. Omit backgrounds, scrollable content and native system buttons outside this pane. Supply actual occupied rectangles in `avoid`.
- `centered` checks horizontal centers. `bottom` gives absolute expected bottom coordinates, e.g. a neighboring toolbar's baseline. Only request these checks for intended alignments. `tolerance` applies to alignment alone and defaults to zero. Touching a boundary is allowed. Crossing it fails.
- Exit 0 means the supplied constraints passed, 1 means a mismatch and 2 means invalid input. Inspect the pictures and the running product as well. These checks cannot detect a lost draft, a dead button or a poor choice of second pane.
