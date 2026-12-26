# Implement for the available space

Checked December 25, 2026. Confirm the project's SDK, linked libraries, app target, runtime and active container before applying a recipe. Recheck the [current releases](https://developer.apple.com/documentation/xcode-release-notes) when those change. Treat platform docs as the contract, screenshots as visual evidence, and your own layout choices as proposals.

## Establish the surface

- **Letterboxing first.** [Apple's SDK comparison](https://developer.apple.com/iphone-duo/prepare/) distinguishes compatibility presentation through iOS 26 SDK, resizing with a reserved status area in 27, and edge-to-edge adaptation with system vertical bars in 27.1+. Check the SDK the installed binary was linked against. Preserve the minimum OS where possible. Guard new symbols at runtime and use an SDK that actually declares them. Check legacy launch, orientation, scene and compatibility settings before adding padding.
- **Let the system supply the edge.** The cover and wide inside view commonly have vertical bars. Tall inside views can return to horizontal bars. An app in the left Split View window can have controls on the left. An inner sheet can have horizontal controls above a host with vertical ones. Use the local container, including inside sheets. Check layout direction when mixing logical and physical edges.
- **Give each edge one owner.** Track what is already consumed by the navigation container, safe-area inset or keyboard avoidance. Keep imagery full bleed where appropriate. Constrain text, hit areas, sticky actions, menus and transient notices inside the remaining space. A floating bar beside content supplies an alignment line. Only a bar overlapping that pane needs bottom clearance. Recalculate on layout, bar, region and keyboard changes.
- **Handle the curve locally.** Active division regions separate usable areas. Occlusions can cover part of a view. Compare interactive frames in the same coordinate space, including supplied margins once. Move a fixed control and its related content together into a fitting region. Let continuous lists and backgrounds flow across the curve when still readable. Do not cut a permanent gap through a flat screen. Use actual hinge context only for a meaningful physical interaction.

## SwiftUI

Prefer a stable `NavigationStack` for one path, `NavigationSplitView` with selection for list and detail, and `TabView` for peer destinations. Keep the selected ID, path, draft keyed by ID, and stream owner above the adapting container. Retain the same editor identity. Avoid `.id(width)`, recreating the whole tree on rotation, and duplicate tasks in two panes. If collapse would hide the active object, drive the preferred compact column from the user's last action.

Use `ArrangementView` for two related pieces of one task without a navigation relationship. For example, `.arrangementViewStyle(.split.axes(.horizontal))` can hide the secondary view when a horizontal split is unsuitable. Provide another way to access it. An inspector, sheet or inline view can be a better compact destination.

A detail column inside an existing navigation container might use this pattern on iOS 27.1+. Let the parent supply the content, actions and a keyboard-aware editor. Check the actual screen for existing bottom insets before adding a bar.

```swift
import SwiftUI

@available(iOS 27.1, *)
struct TaskColumn<BodyContent: View, Editor: View>: View {
    let content: BodyContent
    let editor: Editor
    let find: () -> Void
    let showInfo: () -> Void

    var body: some View {
        content
            .safeAreaBar(edge: .bottom, spacing: 0) { editor }
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button("Find", systemImage: "magnifyingglass", action: find)
                }
                .visibilityPriority(.high)
                ToolbarOverflowMenu {
                    Button("Details", systemImage: "info.circle", action: showInfo)
                }
            }
            .toolbarVerticalCompressionBehavior(.prefersToolbarItems)
    }
}
```

- Use the default placement for standard controls first. Prioritize actions while editing and destinations while browsing (`.prefersTabBar`). Expose a title and symbol. Keep wide or changing text controls together with `.axisBehavior(.horizontalOnly)`. Reserve `.verticalPreferred` for custom items with a viable compact representation. Merge overflow into one menu. Preserve system Back.
- Read `@Environment(\.toolbarVerticalEdge)` for the local toolbar context. A value alone does not measure overlap or determine whether an item actually fits. Query `proxy.reservedRegions(kind: .division)` and `.occlusion` via `onGeometryChange` or `GeometryReader`. Use active frames for displacement. Querying inactive regions is for planning, such as choosing an even column count.
- Keep accessories with the keyboard. Try `safeAreaInset(edge: .bottom)` when the editor should reserve space without bar styling or for older targets. Avoid applying both mechanisms to one editor. Avoid ignoring the keyboard on the whole screen.

## UIKit

Use a navigation controller's items and toolbar, a tab bar controller or a split view controller. A manually placed toolbar does not gain all container behavior. In a split view, let the detail participate in the outer vertical bar and keep sidebar controls local. Check `traitCollection.verticalBarEdge` and observe `UITraitCollection.systemTraitsAffectingVerticalBarEdge` along with size and safe-area changes. Use `navigationItem.verticalBarCompressionBehavior` to set priorities.

Use the owning view's `safeAreaLayoutGuide`, `keyboardLayoutGuide`, and `reservedRegions(kind:)`. For custom bottom chrome, `view.edgeInsets(for: .bar(onEdge: UIRectEdge.bottom, extent: height)).bottom` uses the actual bar height. Check changes in `viewDidLayoutSubviews` or the view's layout callbacks. Avoid applying the entire window's insets to a child column a second time.

## Expo and React Native

Check the installed packages before selecting APIs. [Expo's SDK 58 guidance](https://expo.dev/blog/supporting-iphone-duo) covers native Stack and NativeTabs, `useVerticalBarEdgeIOS()` in `expo-status-bar`, regions from `react-native-reserved-regions` and optional `expo-hinge`. Prefer the project's working native containers. A JS-drawn tab bar needs its own behavior. Check native build support before adding a dependency.

Keep one router state and one shell that assigns columns or sheets. Use parent `onLayout` for pane size, live safe-area insets, and provider-relative regions. Use `useWindowDimensions()` only for window-level decisions. Recompute overlays, toasts, and menu anchors on change. In a native bridge, send view-local bounds, safe edges and active regions together. Resolve RTL once. Avoid both JS keyboard padding and the host's automatic inset for the same area.

## Mobile web and embedded views

Design around the actual container, CSS safe-area environment variables where available, and the visual viewport during keyboard changes. Account for a host that already inset its web view. Use one bounded column or a fit-based grid. Keep controls reachable when no fold geometry is exposed. A website cannot place native toolbar items into the system bar by drawing a vertical stack. Do not infer a hinge from user agent, pixels or aspect ratio. For a hybrid app, use verified host metrics if available. Label viewport simulations separately from device tests.

## Platform references

[Design for iPhone Duo](https://developer.apple.com/videos/play/tech-talks/111466/) covers content alignment and sheets. [Raise the bar](https://developer.apple.com/videos/play/tech-talks/111462/) covers participation, order and compression. [Adaptive layouts](https://developer.apple.com/videos/play/tech-talks/111463/) covers division, occlusion and arrangements.
