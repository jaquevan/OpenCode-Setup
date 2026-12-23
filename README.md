# AI Workspace · OpenCode starter kit

**10 skills · 4 agents · 4 theme choices** for [OpenCode v2](https://opencode.ai/docs/).
Resume interrupted work, finish a feature, review a screen or draft a release.
[Browse the helper catalog and conventions](CATALOG.md).

## Quick start

Install Git, Python 3.9+ and OpenCode v2. Clone once:

```sh
git clone https://github.com/jaquevan/ai-workspace.git
cd ai-workspace
```

**Windows · PowerShell**

```powershell
py -3 install.py --dry-run
py -3 install.py
```

Use `python` if you don't have the `py` launcher. The installer uses
`%USERPROFILE%\.config\opencode` by default and leaves shell selection to
OpenCode. For WSL, install separately inside Linux.

**macOS or Linux**

```sh
python3 install.py --dry-run
python3 install.py
```

Already have OpenCode settings? **Add `--helpers-only`** to install agents
and skills without changing settings, or `--skills-only` for skills alone.
To add just one skill, copy its folder from `opencode/skills/` into your
global OpenCode `skills/` directory, or `.opencode/skills/` for one project.
Check for an existing folder of the same name first.

Open `opencode` in a project. Use `/connect` and `/models` to choose a
provider and model if needed. Use `/reload` in an existing session.
Choose `personal-orchestrator` in the agent picker for coordinated work.
The default agent is unchanged.

## A short workflow to try

1. **Pause:** “Use dev-handoff to save a checkpoint. What's my next five-minute task?”
2. **Resume:** “Use dev-handoff to resume from my last checkpoint. Check what changed.”
3. **Finish:** “Use finish-line. Fix only blockers for the original goal.”
4. **Ship:** “Use release-draft to write a PR description with test evidence.”

Checkpoints and notes are local Markdown under `~/.local/state/ai-workspace/notes/`,
separated by absolute workspace path. Moving a checkout changes its notes path.
Notes don't sync through Git. Like other files you ask an agent to read, their
contents can be sent to your model provider. Keep sensitive data out.

## More examples

- **project-notes** — “Save this as a Later idea: offer a CSV download.”
- **caveman** — “Load the caveman skill for this reply. Why did the build fail?”
  Explicit only, one reply by default. This is an original short-answer style.
- **ui-check** — “Check the signup flow on a narrow screen and with keyboard only.”
- **project-map** — “Trace where the Save button writes data.”
- **debug-local** — “Reproduce the failing test and find the cause.”
- **review-diff** — “Review my uncommitted changes for regressions.”
- **split-changes** — “Plan small commits without touching the index.”

## View settings and switch themes

Press **Ctrl+P → Open settings → Theme**, or run `/themes` in OpenCode.
The installer selects a built-in theme; choose one at first install.
On Windows use `py -3 install.py` instead of `sh install.sh`:

- `sh install.sh` — Zenburn (default)
- `sh install.sh tokyonight` — Tokyo Night
- `sh install.sh opencode` — OpenCode default
- `sh install.sh system` — terminal palette when supported

The [CLI settings](opencode/cli.json) also enable animations, wrap diffs by
word, show the sidebar automatically, hide thinking, and hide the scrollbar.
[General settings](opencode/opencode.jsonc) enable language servers and
select zsh when available on Unix. [Global instructions](opencode/AGENTS.md) apply
across workspaces. Provider choice and sign-ins stay on your machine.

## Updates and removal

The installer copies files into `${XDG_CONFIG_HOME:-$HOME/.config}/opencode`
and skips identical files. It stops before copying if a target differs. To update,
pull the repository, compare the files, then copy only changes you want.
To remove, delete only the copies you installed. Notes are separate.

**Earlier symlink installs:** Before pulling, check `ls -l ~/.config/opencode`
and its `skills/` directory. Back up linked content outside the checkout.
Replace only links pointing into this kit with independent copies before
editing personal settings. Never commit local credentials or notes.
