# Choose a skill

Start with [installation](install-skills.md). In a clone, `./aldo list keyboard` searches the portable selection. Run `python3 scripts/bank.py list` for all skills and optional services. Open a skill below to inspect its instructions before use.

| Pack | Includes |
| --- | --- |
| `core` | `aldo-mode`, `pick-up`, `repro-first`, `task-to-review`, `review-diff` |
| `duo` | `iphone-duo`, `ui-references` |
| `web` | `ui-references`, `frontend-design`, `baseline-ui`, `fixing-accessibility`, `fixing-motion-performance` |

The Claude plugin loads the top-level `skills/` directory. Use the bank for vendored video and design tools, OpenClaw guides and services. Choose personal bridges only for a personal Claude setup. Keep employer work in its approved environment.

## Coding

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`aldo-mode`](../skills/aldo-mode/SKILL.md) | Choose a workflow from the skills already installed. | Project tools |
| [`pick-up`](../skills/pick-up/SKILL.md) | Check a handoff against the actual branch, edits and conflicts. | Git, Python 3 for the helper |
| [`repro-first`](../skills/repro-first/SKILL.md) | Turn a bug report into a repeatable failing case and retest the fix. | Project tools |
| [`task-to-review`](../skills/task-to-review/SKILL.md) | Implement a scoped change and leave a tested patch for review. | Project tools |
| [`review-diff`](../skills/review-diff/SKILL.md) | Trace a regression to a changed line and give a way to reproduce it. | Project tools |

## Interface design

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`iphone-duo`](../skills/iphone-duo/SKILL.md) | Adapt one task to the cover, inner display, fold and keyboard. | Python 3 for checks, target platform for live tests |
| [`ui-references`](../skills/ui-references/SKILL.md) | Compare an interaction with current evidence and test interruptions. | Project tools |
| [`frontend-design`](../skills/frontend-design/SKILL.md) | Build a web interface around a specific task and visual direction. | Project tools |
| [`baseline-ui`](../skills/baseline-ui/SKILL.md) | Check the running screen for hierarchy, spacing and interaction issues. | Project tools |
| [`fixing-accessibility`](../skills/fixing-accessibility/SKILL.md) | Repair keyboard, focus, labeling and contrast issues. | Project tools |
| [`fixing-motion-performance`](../skills/fixing-motion-performance/SKILL.md) | Track down layout work and stutter during an animation. | Project tools |
| [`design-taste-frontend`](../vendor/skills/design-taste-frontend/SKILL.md) | Art-direct a site and inspect rendered pages in Chrome. | Vendored, Node 22 and Chrome for the inspector |

## Writing and applications

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`unslop`](../skills/unslop/SKILL.md) | Edit a selected draft in the author’s voice when explicitly invoked. | Project tools |
| [`resume-craft`](../skills/resume-craft/SKILL.md) | Tailor a résumé to a role using evidence from the applicant. | Project tools |
| [`job-apply`](../skills/job-apply/SKILL.md) | Prepare an application draft and screenshots for approval. | Private answers and browser control |

## Remote work and accounts

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`remote-handoff`](../skills/remote-handoff/SKILL.md) | Run a task on a configured machine and verify its output. | Configured worker, interactive login for display tests |
| [`fleet-operate`](../skills/fleet-operate/SKILL.md) | Inspect machines, profiles, skill releases and deployment plans. | [`fleet-tools`](modules/fleet-tools.md) |
| [`fleet-secrets`](../skills/fleet-secrets/SKILL.md) | Use the configured vault for project credentials. | [`vault`](modules/vault.md) |
| [`fleet-debug`](../skills/fleet-debug/SKILL.md) | Check a specific Claude login directly when explicitly requested. | Personal Claude and Fleet debug settings |
| [`orchestrate-trifecta`](../skills/orchestrate-trifecta/SKILL.md) | Coordinate authorized builds and independent reviews across T3 accounts. | Personal Claude, T3 Code and [role configuration](../skills/orchestrate-trifecta/README.md) |

## Claude bridges

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`codex-image`](../skills/codex-image/SKILL.md) | Generate or edit a raster image with the native Codex CLI. | Personal Claude and native Codex |
| [`codex-3d`](../skills/codex-3d/SKILL.md) | Build and inspect 3D assets or animatable geometry with Codex. | Personal Claude, Codex and optional Blender |
| [`codex-computer-use`](../skills/codex-computer-use/SKILL.md) | Exercise a running interface and collect visual evidence with Codex. | Personal Claude, Codex and browser dependencies |

## Video

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`brag`](../vendor/skills/brag/SKILL.md) | Make a short launch video from a working website. | [`video`](modules/video.md) |
| [`hyperframes-core`](../vendor/skills/hyperframes-core/SKILL.md) | Set up one renderable HyperFrames composition. | [`video`](modules/video.md) |
| [`hyperframes-creative`](../vendor/skills/hyperframes-creative/SKILL.md) | Plan the visual direction, audio and sequence of a video. | [`video`](modules/video.md) |
| [`hyperframes-animation`](../vendor/skills/hyperframes-animation/SKILL.md) | Animate a scene so it still works after a seek. | [`video`](modules/video.md) |
| [`hyperframes-keyframes`](../vendor/skills/hyperframes-keyframes/SKILL.md) | Define camera moves and keyframe transitions. | [`video`](modules/video.md) |
| [`hyperframes-cli`](../vendor/skills/hyperframes-cli/SKILL.md) | Validate, preview and render a composition. | [`video`](modules/video.md) |

## OpenClaw

| Skill | Use it to | Needs |
| --- | --- | --- |
| [`canvas-planning`](../bank/skills/canvas-planning/SKILL.md) | Plan coursework with an authorized Canvas LMS integration. | OpenClaw and Canvas LMS access |
| [`shared-resource-review`](../bank/skills/shared-resource-review/SKILL.md) | Read a shared document and identify its deliverables. | OpenClaw |
| [`survey-requirements-review`](../bank/skills/survey-requirements-review/SKILL.md) | Prepare an offline checklist of form requirements. | OpenClaw |

The [vendor lock](../skills/external.lock.json) pins the six video skills and `design-taste-frontend`. See [provenance](provenance.md) for notices. Provider-managed skills stay with their providers.
