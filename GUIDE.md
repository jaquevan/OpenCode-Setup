# Setup and recovery

Run commands in the cloned kit. Substitute `py -3` for `python3` on Windows.
The installer uses the standard library, copies files, and never signs in,
downloads plugins or changes the active model.

## Other tools

Choose one target at a time. `python3 install.py --interactive` prompts for
a target and asks before writing. Explicit alternatives:

```sh
python3 install.py --tool codex --dry-run
python3 install.py --tool claude --dry-run
python3 install.py --tool cursor --dry-run
python3 install.py --tool copilot --dry-run
```

Remove `--dry-run` to install. Targets are `$CODEX_HOME/skills` (default
`~/.codex/skills`), `~/.claude/skills`, `~/.cursor/skills`, and
`~/.copilot/skills`. These adapters install shared skills and translate
commands into explicit `workspace-<command>` skills. Select the skill from
your client's picker, e.g. `workspace-teach`. Client versions differ in
discovery, invocation and whether they honor manual-only metadata. Native
agents, terminal preferences and slash templates are OpenCode-only.
Use `--skills-only` for just the shared skills. On OpenCode,
`--helpers-only` adds commands and agents without replacing settings.

## Local memory

```sh
python3 memory.py "/path/to/a/git/project"
```

Use Git 2.31+. This adds `/.ai/` to the project's local Git exclude file
and creates six Markdown pages. It refuses tracked or unrelated `.ai`
content. Use `CONTEXT.md` for stable facts, `DECISIONS.md` for tradeoffs,
`ROADMAP.md` for milestones, `NEXT.md` for the next action, `PARKING-LOT.md`
for later ideas and `SESSION.md` for checkpoints. No background logging.
Ask “Save this checkpoint with dev-handoff” before leaving.

Git exclusion does not encrypt notes or prevent agents reading them.
To move computers, initialize memory on the destination, then privately
transfer only the six reviewed Markdown pages. Never force-add `.ai/`.
Without a notebook, project-notes uses the original home-directory location.

## Updates, backups and rollback

Repeat the same `--tool` and scope flags for every operation. Backup includes
only known kit paths in the chosen scope (including locally edited content);
it is not a full application backup. Keep snapshots private. They live under
`~/.local/state/opencode-setup/installs/` or `$XDG_STATE_HOME/opencode-setup/installs/`.

```sh
python3 install.py --backup
git pull --ff-only
python3 install.py --update --dry-run
python3 install.py --update
python3 install.py --uninstall --dry-run
```

An update adds missing files and replaces unchanged installer-owned files.
It leaves local edits and the existing CLI theme alone. To update CLI
defaults explicitly, use `python3 install.py tokyonight --update`.
An uninstall removes only unmodified files owned by this installer; remove
`--dry-run` to apply. Neither operation deletes notes. Older releases
without ownership records require manual comparison and merging.

Updates, restores and uninstalls that change files print an automatic
backup ID. To undo one operation, use that ID, not a previous full backup:

```sh
python3 install.py --restore 012345abcdef --dry-run
python3 install.py --restore 012345abcdef --interactive
```

Replace the sample ID. Restore overwrites matching paths with saved contents;
previously absent, unchanged managed files are removed. It only handles paths
known to this checkout. Keep the corresponding kit version available.

## Troubleshooting

- **Conflicting file or symlink:** compare manually or use `--skip-existing`.
  For early symlink installs, back up link targets outside the clone before
  replacing the links with copies. Never commit personal settings.
- **Missing helper:** check `--dry-run`, verify the target home, then `/reload`
  in OpenCode. Look for project overrides or client-reserved slash names.
  In other clients, open a fresh session and look for `workspace-` skills.
- **No Python launcher:** use `python` if it points to Python 3.9 or newer.
- **Notebook refused:** verify the Git root and `git check-ignore -v .ai/NEXT.md`.
  Keep existing files intact and use home-directory notes if necessary.
