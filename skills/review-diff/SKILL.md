---
name: review-diff
description: Review a patch for concrete regressions before merge. Use when asked for a read-only code review, a second look at a branch, or a check of staged changes.
---

# Review the change

Identify exactly which change the user means. For a staged review, inspect `git diff --cached`. For a working tree, check both diffs and relevant new files. For a branch, confirm its intended base and review `git diff BASE...HEAD`. For a PR, use its actual head and target. State any scope you could not verify.

1. Read the change and the behavior it promises. Follow the altered path through callers and the closest tests. Check what existing users, saved state and in-flight operations experience after the change.
2. Pick the boundary most likely to break. Try one concrete input on the proposed change and compare with the previous behavior. For example, edit a draft, close a pane while saving, then reopen it. Look for a second write or the return of old text. Prefer a focused test in an isolated environment when available.
3. Challenge each candidate finding. Locate the guard that might already prevent it. Retain only problems introduced or exposed by this change with a credible trigger and consequence. Distinguish a reproduced failure from an inference you can trace through code.
4. Leave the author's files, index and published reviews alone. A review request alone does not authorize edits or posting comments.

Lead with the most consequential finding. For each, name the changed file and line, trigger, observed or predicted result, and smallest corrective change. Include a regression check where useful. If nothing qualifies, say so and identify the largest remaining gap. Avoid style preferences and speculative checklists.
