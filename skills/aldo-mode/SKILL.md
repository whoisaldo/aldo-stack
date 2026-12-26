---
name: aldo-mode
description: Pick the smallest workflow for a coding task in aldo-stack. Use when asked for aldo-mode or an end-to-end change, from investigating the current state to a verified result.
---

# Aldo mode

Identify what the user should be able to do when the work is finished and where they want you to stop. Read the repository instructions and inspect the relevant code. An explanation, a review and a request to change code have different outcomes.

Use only skills installed in the current environment. If a helper is missing, use the project's normal tools for the same task. Report any missing capability that prevents verification. A standalone install works without Fleet, T3, other models or a second machine.

| If the user needs… | Start with | Evidence to return |
| --- | --- | --- |
| Context after a pause or handoff | `pick-up` | Current revision, local changes and the first unresolved step |
| A repeatable failure | `repro-first` | One trigger, the failure signal and a passing comparison |
| A scoped fix or feature | `task-to-review` | Focused diff, actual checks and remaining risk |
| A second look at a patch | `review-diff` | Introduced problems with a trigger, a location and a way to verify |
| A Duo interaction or fold regression | `iphone-duo` | Same task on the cover and inside, including a transition under input |
| UI built from a reference | `ui-references` then `frontend-design` for web apps | Matching state in the running app and any visible differences |
| An accessibility or animation repair | `fixing-accessibility` or `fixing-motion-performance` | The input or motion case that exposed the problem, retested |
| A check on another machine | `remote-handoff` | Revision, execution environment and evidence from the target |
| An explicitly requested multi-account T3 build | `orchestrate-trifecta` | Configured roles, checked builder output and review findings resolved |

Use one primary workflow. A resumed bug fix might need a quick Git check, a reproduction and a patch. Keep the same goal and evidence through all three. Skip steps that cannot change the answer. If you are already a delegated worker, stay within your assigned task.

## Boundaries

- Keep local work local unless the request includes an outward action. Preparing a patch, opening a PR, merging and deploying are separate decisions.
- Preserve unrelated edits, private references and the selected account. Respect employer restrictions and each specialized skill's model requirements.
- Use the user's configured providers only when delegated work is authorized. Never enable services, create accounts or set up a fleet just to run a skill.
- Report the result first. Include how to reproduce it, which checks actually ran and any gaps. If work pauses, leave a short checkpoint.
