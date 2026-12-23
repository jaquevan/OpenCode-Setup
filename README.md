# Personal OpenCode

For macOS or Linux with zsh, Git, GitHub CLI and [OpenCode v2](https://opencode.ai/docs/).
Sign in to GitHub with `gh auth login` if necessary.

```sh
gh repo clone jaquevan/ai-workspace ~/ai-workspace
cd ~/ai-workspace
sh install.sh
opencode
```

Use `/connect` to sign in with your personal provider and `/models` to
choose a model. Use `/reload` if OpenCode was already running. Try
“Use project-map to show me how this app starts” in a project.

The installer links individual files and skill folders under
`${XDG_CONFIG_HOME:-$HOME/.config}/opencode`. Keep this checkout in place.
It stops on conflicts before linking. Review any existing settings and move
conflicting files to a backup outside this repository before retrying.
To uninstall, unlink only the links pointing here and restore your backups.

Run `git pull --ff-only` here to receive updates. Edits to linked settings
also change this checkout. Review `git diff` before committing; never put
credentials in tracked files. Sign in separately on each device.

Includes Zenburn, word-wrapped diffs, automatic sidebar, hidden thinking,
no scrollbar, animations, zsh, LSP, and five personal development skills:
project-map, debug-local, review-diff, split-changes, dev-handoff.
