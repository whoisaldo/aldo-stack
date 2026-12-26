# Install aldo-stack

Pick one route per skill so the same instruction doesn't appear twice. A fresh chat should see the new skills. The [catalog](https://github.com/whoisaldo/aldo-stack/blob/main/docs/skills.md) lists prerequisites.

## From a project

Use the [skills CLI](https://github.com/vercel-labs/skills) to select specific skills. These examples copy files into the current project.

```sh
npx skills add whoisaldo/aldo-stack --skill pick-up repro-first review-diff -a codex --copy
npx skills add whoisaldo/aldo-stack --skill iphone-duo ui-references -a claude-code --copy
```

Try `$pick-up Where did I leave this branch?` in Codex or `/iphone-duo Check the editor when the keyboard opens` in Claude Code.

## From a clone

The local tool uses Python 3.11+ and the standard library. It reads the reviewed file inventory and never signs into an account or installs a service. On Windows use `python aldo` instead of `./aldo`.

```sh
git clone https://github.com/whoisaldo/aldo-stack.git
cd aldo-stack
./aldo list
./aldo list fold
./aldo install core --agent codex --project ../my-app
./aldo install core --agent codex --project ../my-app --apply
./aldo doctor core --agent codex --project ../my-app
```

Replace `../my-app` with an existing project. Use `core`, `duo`, `web` or a single name from `./aldo list`. Codex uses `.agents/skills/` and Claude uses `.claude/skills/` inside that project.

- Preview lists each destination. Adding `--apply` copies missing skills and verifies them. If a folder contains edits, extra files or a symlink, the installer stops before copying any skill in the selection.
- `doctor` compares the selected files with your local checkout. Exit 0 means all are current, 1 means a missing or different install, and 2 means an input or filesystem error. A matching copy says nothing about device or account access.
- To update, compare against a newer checkout. Review differences, move the old folder to a backup outside the agent's skill directory, then repeat the install. Reapply any customizations deliberately. Remove a skill by moving its folder out of that directory.

## Offline

Download a ZIP and `SHA256SUMS` from the [same release](https://github.com/whoisaldo/aldo-stack/releases). Compare the archive's SHA-256 to the matching line before extracting it. For example on macOS, run `shasum -a 256 aldo-duo.zip`.

From the extracted folder copy each desired folder under `skills/` into your project's skill directory. Keep its scripts, notices, examples and references together. Preserve any existing destination. A Duo kit includes a synthetic test you can run immediately.

```sh
python3 skills/iphone-duo/scripts/check_fold.py skills/iphone-duo/examples/fold.json
```

To make a ZIP from a clone, run `./aldo pack duo --output ../aldo-duo.zip`. Choose a new output filename. The command prints the checksum.

## Claude Code plugin

The plugin exposes the skills in the repository's `skills/` directory. Some require external tools. Only enable personal account workflows in a personal environment. Run these commands in Claude Code.

```text
/plugin marketplace add whoisaldo/aldo-stack
/plugin install aldo-workflow@aldo-stack
/aldo-workflow:pick-up Where did I leave this branch?
```

If the marketplace was registered under the former repo name, remove the old registration after backing up any customization and add this one. The plugin keeps its `aldo-workflow` name so existing slash commands keep the same prefix. See [Claude plugin management](https://code.claude.com/docs/en/discover-plugins) for update and removal commands.

## Fleet, vendored skills and OpenClaw

Use `python3 scripts/bank.py list` in a full checkout, then plan and export a selection. For example, this exports two skills with their setup notes.

```sh
python3 scripts/bank.py plan --skill unslop --skill design-taste-frontend
python3 scripts/bank.py pull --skill unslop --skill design-taste-frontend --output ../writing-and-design
```

In an exported kit follow `README.md` and `selection.json`. Keep the selected folders intact. The bank uses `skills/` for project skills, `vendor/skills/` for pinned upstream skills and `bank/skills/` for three optional OpenClaw guides. Put OpenClaw guides in the configured workspace's `skills/` directory and run `openclaw skills check`. Canvas LMS needs a separate authorized integration.

For managed profiles see the [Fleet walkthrough](https://github.com/whoisaldo/aldo-stack/blob/main/docs/walkthrough.md). Keep `.claude-only` bridges out of Codex and employer environments. Leave synced, built-in and plugin-managed skills under provider control.
