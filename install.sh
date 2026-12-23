#!/bin/sh
set -eu
cd "$(dirname "$0")"
src="$PWD/opencode"
dest="${XDG_CONFIG_HOME:-$HOME/.config}/opencode"
if ! command -v zsh >/dev/null; then
  echo "Install zsh first or adapt the shell setting." >&2
  exit 1
fi
for file in "$dest" "$dest/skills"; do
  if [ -L "$file" ]; then
    echo "Existing symlink: $file. Review it before installing." >&2
    exit 1
  fi
done
if [ -e "$dest/opencode.json" ] || [ -L "$dest/opencode.json" ]; then
  echo "Existing opencode.json: merge manually before installing." >&2
  exit 1
fi
set -- cli.json opencode.jsonc AGENTS.md skills/project-map skills/debug-local \
  skills/review-diff skills/split-changes skills/dev-handoff
for item do
  target="$dest/$item"
  if [ -L "$target" ] && [ "$(readlink "$target")" = "$src/$item" ]; then
    continue
  fi
  if [ -e "$target" ] || [ -L "$target" ]; then
    echo "Existing $target — back it up or merge manually first." >&2
    exit 1
  fi
done
mkdir -p "$dest/skills"
for item do
  [ -L "$dest/$item" ] || ln -s "$src/$item" "$dest/$item"
done
echo "Linked personal OpenCode settings in $dest"
