"""Install a reviewed set of OpenCode files without replacing local settings."""
import argparse
import json
import os
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "opencode"
TOOLS = ("opencode", "codex", "claude", "cursor", "copilot")
THEMES = ("zenburn", "tokyonight", "opencode", "system")


def destination(tool):
    home = Path.home()
    if tool == "opencode":
        return Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config") / "opencode"
    if tool == "codex":
        return Path(os.environ.get("CODEX_HOME") or home / ".codex")
    return home / f".{tool}"


def payload(tool, theme, skills_only, helpers_only):
    files = {p.relative_to(SOURCE): p.read_bytes() for p in SOURCE.glob("skills/*/SKILL.md")}
    if skills_only:
        return files
    for command in SOURCE.glob("commands/*.md"):
        if tool == "opencode":
            files[command.relative_to(SOURCE)] = command.read_bytes()
        else:
            # Avoid client built-ins and collisions with shared skills.
            name = "workspace-" + command.stem
            text = command.read_text(encoding="utf-8").replace("$ARGUMENTS", "Use the user's request.")
            header = (f"---\nname: {name}\ndescription: Explicitly requested "
                      f"workspace {command.stem} workflow.\ndisable-model-invocation: true\n---\n")
            files[Path("skills") / name / "SKILL.md"] = (header + text).encode()
    if tool != "opencode":
        return files
    files.update({p.relative_to(SOURCE): p.read_bytes() for p in SOURCE.glob("agents/*.md")})
    if not helpers_only:
        files[Path("AGENTS.md")] = (SOURCE / "AGENTS.md").read_bytes()
        for name in ("cli.json", "opencode.jsonc"):
            config = json.loads((SOURCE / name).read_bytes())
            if name == "cli.json":
                config["theme"]["name"] = theme
            elif os.name == "nt" or not shutil.which("zsh"):
                config.pop("shell", None)
            files[Path(name)] = (json.dumps(config, indent=2) + "\n").encode()
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", nargs="?", default="zenburn", choices=THEMES)
    parser.add_argument("--tool", choices=TOOLS, default="opencode")
    parser.add_argument("--interactive", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--skills-only", action="store_true")
    group.add_argument("--helpers-only", action="store_true", help="Skills and agents only")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.interactive:
        args.tool = input(f"Tool {TOOLS} [{args.tool}]: ").strip() or args.tool
        if args.tool not in TOOLS:
            parser.error("Unknown tool")
        if args.tool == "opencode" and not (args.skills_only or args.helpers_only):
            args.theme = input(f"Theme {THEMES} [{args.theme}]: ").strip() or args.theme
            if args.theme not in THEMES:
                parser.error("Unknown theme")
    root = destination(args.tool)
    files = payload(args.tool, args.theme, args.skills_only, args.helpers_only)
    if Path("opencode.jsonc") in files:
        if os.path.lexists(root / "opencode.json"):
            parser.error("Existing opencode.json. Try --helpers-only.")

    pending = {}
    for relative, data in sorted(files.items()):
        target = root / relative
        for folder in target.parents:
            if folder.is_symlink() or getattr(folder, "is_junction", lambda: False)():
                parser.error(f"Review linked directory first: {folder}")
            if folder.exists() and not folder.is_dir():
                parser.error(f"Not a directory: {folder}")
            if folder == root:
                break
        if os.path.lexists(target):
            if not target.is_symlink() and target.is_file() and target.read_bytes() == data:
                continue
            parser.error(f"Existing settings differ: {target}. Back up and merge manually.")
        pending[target] = data

    if args.interactive and not args.dry_run:
        if input(f"Install {len(pending)} files in {root}? [y/N] ").lower() != "y":
            return
    for target, data in pending.items():
        print(target)
        if not args.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(data)
    print(f"{len(pending)} files {'planned' if args.dry_run else 'installed'} in {root}")


if __name__ == "__main__":
    main()
