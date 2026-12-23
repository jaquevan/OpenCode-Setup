# Contributing

One behavior per commit. Include a user prompt, expected result and what
you tested. Keep source definitions under `opencode/` and follow the
[catalog conventions](CATALOG.md). Avoid duplicate IDs and tool-specific
assumptions in shared skills. Describe any new write or network behavior.
Use sample data; don't include local settings, credentials or real notes.

Regenerate the searchable library with `python3 catalog.py` and commit
`docs/catalog.js` with helper edits. Open `docs/index.html` for setup or
`docs/helpers.html` to preview the searchable catalog offline.
Run `python3 -m unittest`, `python3 install.py --dry-run` and `git diff --check`.
On Windows replace `python3` with `py -3`. Verify a real example in the
affected client when available. CI checks installation on three OSes.
Use a focused pull request and document remaining gaps.

For maintainers: publish from a green commit with a `vMAJOR.MINOR.PATCH`
tag, a summary of user-facing changes and migration notes. Revert an
individual change with `git revert <commit>` and run checks again. Undo
dependent commits newest first. A repository revert does not restore files
already copied by the installer; use the local snapshot for that.
