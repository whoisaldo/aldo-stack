<img src=".claude-plugin/icon.png" alt="" width="78" align="right">

# aldo-stack

I start a lot of coding tasks from my phone. By the time I get back to my laptop, I want to know what changed, how to reproduce it, and which checks actually ran.

I built this set of skills for Claude Code and Codex. Start with one. The [multi-machine setup](docs/walkthrough.md) is optional.

## Pick a task

| Say | Skill | Where it stops |
| --- | --- | --- |
| “Where did I leave this branch?” | [`pick-up`](skills/pick-up/SKILL.md) | Checks the handoff against Git and identifies the next step. Leaves the checkout alone. |
| “Show me how to make it fail.” | [`repro-first`](skills/repro-first/SKILL.md) | Gives you a repeatable case. If you asked for a fix, runs that same case again afterward. |
| “Fix it and leave me the diff.” | [`task-to-review`](skills/task-to-review/SKILL.md) | A tested patch. You decide when to publish it. |
| “What could break if I merge this?” | [`review-diff`](skills/review-diff/SKILL.md) | Reports a trigger and a location for each regression it finds. Leaves the patch alone. |
| “Keep the draft when I unfold my phone.” | [`iphone-duo`](skills/iphone-duo/SKILL.md) | Checks the cover, inner display, keyboard and the transition between them. |
| “Match this interaction.” | [`ui-references`](skills/ui-references/SKILL.md) | Compares a running screen with a current example, including interrupted motion. |
| “Run this on the Windows GPU.” | [`remote-handoff`](skills/remote-handoff/SKILL.md) | Reports which build ran, where it ran and where to find the output. |
| “Split this build across my configured accounts.” | [`orchestrate-trifecta`](skills/orchestrate-trifecta/README.md) | Coordinates builders and independent reviews in T3 Code. |

If you want the agent to choose, use [`aldo-mode`](skills/aldo-mode/SKILL.md). It works with the skills you have installed.

## Install

For the five coding workflows, run this from your project.

```sh
npx skills add whoisaldo/aldo-stack --skill aldo-mode pick-up repro-first task-to-review review-diff
```

For iPhone Duo work, use this pair.

```sh
npx skills add whoisaldo/aldo-stack --skill iphone-duo ui-references
```

Pick your agent in the installer. In a new session, use `$iphone-duo` in Codex or `/iphone-duo` in Claude Code. [Other install options](docs/install-skills.md) include the Claude plugin and offline kits.

For the Claude plugin with all 22 skills from `skills/`, run this in Claude Code.

```text
/plugin install aldo-workflow --marketplace whoisaldo/aldo-stack
```

The plugin keeps its `/aldo-workflow:` prefix. Use `/aldo-workflow:pick-up` to start.

### Prefer a local install?

Download [Core](https://github.com/whoisaldo/aldo-stack/releases/latest/download/aldo-core.zip), [Duo](https://github.com/whoisaldo/aldo-stack/releases/latest/download/aldo-duo.zip) or [Web](https://github.com/whoisaldo/aldo-stack/releases/latest/download/aldo-web.zip) for offline use. Or clone this repo and preview exactly what would land in your project.

```sh
./aldo list
./aldo install duo --agent codex --project ../my-app
./aldo install duo --agent codex --project ../my-app --apply
./aldo doctor duo --agent codex --project ../my-app
```

Use `--agent claude` for Claude Code. The installer skips identical copies and stops if it finds local changes. It requires Python 3.11+ and works offline.

## A task I'd hand off

```text
$iphone-duo Open a conversation, type two lines, unfold the phone,
then fold it again. Keep the cursor and the draft. Make sure the last
message clears the keyboard. Show me which states you actually tested.
```

A blank conversation can stay in one readable column. When you're switching threads, it's useful to keep the list beside the active conversation. The [screen guide](skills/iphone-duo/references/screens.md) walks through both layouts. The [frame checker](skills/iphone-duo/references/testing.md) catches overlaps and alignment errors in measured views. The [fold checker](skills/iphone-duo/scripts/check_fold.py) flags a lost draft, moved caret, changed reading position or extra send even if everything looks fine on return.

## When a task needs more

- [All skills and requirements](docs/skills.md) covers the rest of the stack, including writing, accessibility, visual QA, 3D, video and applications.
- [Fleet walkthrough](docs/walkthrough.md) shows how I run work on another machine, handle account limits and get paged when a task needs me. See the [CLI reference](docs/fleet-cli.md) for configuration.
- [A real review loop](skills/codex-computer-use/examples/README.md) shows how a CSS fix expanded a grid track and what fixed it on the next pass.

The short command list takes inspiration from [Theo's tstack](https://github.com/t3dotgg/tstack). My code and docs are [MIT licensed](LICENSE). [Third-party notices](docs/provenance.md) and [public release checks](docs/public-release.md) live with the source.
