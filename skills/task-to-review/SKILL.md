---
name: task-to-review
description: Implement a scoped change and leave a tested diff ready for a human to review. Use for a feature, bug fix, refactor or PR preparation with a clear stopping point.
---

# Take a change to review

**Define the test before editing.** Convert the request to an observable outcome. For a bug, reproduce it and keep the failure signal. For a feature, pick a representative input and one case that must stay unchanged. Use the project's existing test harness.

**Isolate the work.** Check the base and current diff. Use the task's branch and worktree or create a separate one for new work. Preserve existing edits. If Fleet is configured, `fleet task` and `fleet lease` can coordinate shared workspaces and heavy builds. Ordinary Git and the project's build commands are sufficient otherwise.

**Make the smallest complete change.** Trace the behavior to the code that owns it. Update related callers, tests and documentation together. Avoid incidental rewrites. Run the decisive check first, then the broader checks the project requires.

**Read the result as a reviewer.** Compare the full patch with the base, including new files and generated output. Check for unintended changes, stale assumptions, missing error paths and local data. For UI, exercise the affected interaction, including a canceled or interrupted attempt. Keep screenshots and preview links private unless sharing them is authorized.

**Stop at the requested boundary.** Hand back a reviewable patch by default. Open or update a PR only when requested and resolve applicable findings. Preserve the user's control over merging and deployment.

Report the behavior change, a way to verify it, the checks and any remaining risk. Name the first blocked check and what you could still verify if the environment was incomplete.
