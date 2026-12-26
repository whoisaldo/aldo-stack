---
name: repro-first
description: Reproduce a reported regression, isolate its cause and prove the fix with the same check. Use for "repro first", intermittent bugs, or a failing test that may be blaming the wrong code.
---

# Reproduce the failure

Turn the report into one falsifiable prediction. Identify the starting state, action, expected result and actual result. Preserve the user's scope. If they want a reproduction only, stop once another person can repeat it.

1. Inspect the failing path and its closest passing neighbor. Pin down the relevant revision, inputs, environment and timing. Choose the smallest test that still exercises the real boundary. A failing mock of the expected implementation proves little.
2. Run the check before editing production code. Confirm it fails for the reported reason. A missing dependency, unrelated assertion, or unavailable service is a setup issue. Capture a short failure signal without private data.
3. Change one variable. Compare a fresh launch with a resume, an empty draft with a populated one, or an older build with the current one. For races, control the ordering if possible. Otherwise report failures per attempt and the conditions. Avoid adding sleeps to make a test pass.
4. If the failure remains elusive, state what you tried and what observation would separate the remaining explanations. Instrument narrowly when authorized. Never manufacture a failure or claim a confirmed cause from a plausible guess.
5. When a fix is requested, change the smallest responsible behavior. Run the original check unchanged and its closest negative control. Keep a regression test when the project has a suitable harness. Remove temporary probes. Run the relevant wider checks.

Give the user the reproduction, the causal observation and the before/after result. For example, opening the keyboard twice causes two submissions only after a resize. One resize created a second subscriber. The same sequence now submits once, and a second intentional tap still works.
