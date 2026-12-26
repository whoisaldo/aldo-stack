---
name: pick-up
description: Resume interrupted coding work, check a stale handoff against Git, or leave a checkpoint for the next session. Use for "pick this up", "where did I leave off?" and "leave a checkpoint".
---

# Pick up a task

Recover the user's goal first. A branch name or the most recent commit is weak evidence of intent. For a status question, inspect and report. For a request to continue, use the original scope and work through the remaining steps.

1. Find the task's actual checkout and any prior checkpoint. Read the repository instructions. Run `python3 <skill-folder>/scripts/snapshot.py <checkout>` for a local inventory, or inspect `git status --short --branch`, `git rev-parse HEAD` and the staged and unstaged diffs directly. The helper never fetches. A tracking branch can be stale.
2. Compare the recorded commit with the current one. If it is a verified ancestor, inspect the intervening changes. If branches diverged or the recorded object is missing, identify the current implementation and tests before proposing a new patch. Never reset, switch branches or discard edits to match an old note.
3. Separate finished work from unverified claims. Read the relevant hunks and rerun the smallest decisive check. A green check at a different commit, on a different machine, or before local edits needs fresh evidence. If another contributor already solved it, show that evidence and leave the code alone.
4. Resume at the first unresolved step when authorized. Preserve unrelated changes and the existing publishing boundary. Ask only when competing interpretations would change what gets edited.

## Leave a checkpoint

Return it in the conversation unless the user asks for a file. Include only information the next session needs. Keep local paths, personal data and raw logs out of public artifacts.

```text
Goal       Keep the draft when a split view collapses.
Base       feature/drafts at <commit>. Local edits in Editor.swift.
Verified   The same test passes on the cover and fails after a fold.
Remaining  The inspector still creates a second editor on collapse.
Next       Trace editor identity in the detail route, then rerun the fold test.
Boundary   Local fix and tests only.
```
