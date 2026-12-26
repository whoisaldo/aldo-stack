---
name: fixing-motion-performance
description: Find and fix a slow or interrupted web animation, drag gesture, resize or scroll interaction. Use for dropped frames, layout work or motion that leaves controls in the wrong state.
---

# Find the missed frame

Run the actual interaction with representative content. Record the browser, viewport, device and load. Establish what moves, what stays fixed, where focus ends and what a second input should do. Use a performance recording when possible. A screenshot cannot establish timing.

1. Reproduce once at normal speed. Interrupt before completion. Repeat with reduced motion. Distinguish a delayed response, uneven frames and an incorrect final state.
2. Trace the expensive frame. Look for a synchronous measurement after a DOM write, a broad component rerender, a large repaint, expensive filters or work attached to every input event. Compare one change at a time. If no profiler is available, describe the cause as a hypothesis.
3. Match the repair to the evidence. Batch geometry reads before writes. Localize updates. Prefer transforms or opacity for purely visual changes. Keep real layout when siblings need to reflow. Reduce the area painted before adding layers. Remove temporary layer hints after the transition.
4. Make interruption safe. Cancel superseded work, clean up listeners and allow reversal from the current position. Never rely on an animation finishing to restore interaction or navigation. In reduced motion, deliver the same state and focus immediately or with a subdued transition.
5. Replay the identical sequence. Compare equivalent traces and check for clipping, stale hit targets and focus loss. Keep the existing animation library unless the requested work includes replacing it.

Report a measured change in frame or interaction time when available. Otherwise name the visible improvement and what remains unmeasured. For a review, give the trigger and the smallest testable repair.
