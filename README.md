# OpenCode Setup

Resume a project, focus on one change and get it ready to ship.
**17 skills · 10 agents · 14 commands · 4 built-in theme choices.**

[Set up local or hosted models](https://jaquevan.github.io/OpenCode-Setup/) ·
[Search helpers and preview themes](https://jaquevan.github.io/OpenCode-Setup/helpers.html) ·
[Helper catalog](CATALOG.md) · [Other tools, memory and recovery](GUIDE.md) ·
[Releases](https://github.com/jaquevan/OpenCode-Setup/releases) ·
[Contributing](CONTRIBUTING.md) · [MIT](LICENSE)

## Quick start

Install [OpenCode v2](https://opencode.ai/docs/), Git and Python 3.9+.

```sh
git clone https://github.com/jaquevan/OpenCode-Setup.git
cd OpenCode-Setup
```

**Windows PowerShell:** `py -3 install.py --interactive`

**macOS / Linux:** `python3 install.py --interactive`

Use `--dry-run` to preview changes. Already have settings? Add
`--helpers-only` for agents, skills and commands, or `--skills-only`
for shared skills. Use `--skip-existing` to avoid conflicts.
The [guide](GUIDE.md) covers Codex, Claude Code, Cursor and Copilot adapters.

Open `opencode` in a project. Use `/connect` and `/models` if needed.
Use `/reload` in an existing session. Select `personal-orchestrator` for
coordinated tasks or keep your usual agent.

## Try a workflow

1. **Start:** `/new-project A local reading list with a single add form.`
2. **Focus:** `/focus Finish only the add and save flow.`
3. **Pause:** “Park import/export for later and save a dev-handoff checkpoint.”
4. **Resume:** “Use resume. What changed and what can I finish in five minutes?”
5. **Verify:** `/test Check empty and duplicate entries.`
6. **Ship:** `/release Draft notes from the last release to HEAD.`

For optional local memory run `python3 memory.py /path/to/project` from this
kit. [Learn how to move notes privately](GUIDE.md#local-memory).

## Settings

OpenCode files go under `~/.config/opencode` (`%USERPROFILE%\.config\opencode`
on Windows) unless `XDG_CONFIG_HOME` is set. CLI settings use Zenburn, word
wrapping, automatic sidebar, hidden thinking, no scrollbar and animations.
Use `/themes` or **Ctrl+P → Open settings → Theme** to switch. Installer
choices: `zenburn`, `tokyonight`, `opencode`, `system`. Runtime settings enable
LSP and select zsh when available on Unix. No provider or credential is bundled.
