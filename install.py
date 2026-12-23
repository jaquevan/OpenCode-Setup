"""Install a reviewed set of OpenCode files without replacing local settings."""
import argparse
import json
import os
from pathlib import Path
import shutil
from lifecycle import apply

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
    parser.add_argument("theme", nargs="?", choices=THEMES)
    parser.add_argument("--tool", choices=TOOLS, default="opencode")
    parser.add_argument("--interactive", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--skills-only", action="store_true")
    group.add_argument("--helpers-only", action="store_true", help="Skills and agents only")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-existing", action="store_true", help="Skip conflicting paths")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--backup", action="store_true")
    action.add_argument("--restore", metavar="ID", help="Restore snapshot, including previously absent files")
    action.add_argument("--update", action="store_true")
    action.add_argument("--uninstall", action="store_true")
    args = parser.parse_args()
    if args.interactive:
        args.tool = input(f"Tool {TOOLS} [{args.tool}]: ").strip() or args.tool
        if args.tool not in TOOLS:
            parser.error("Unknown tool")
        if args.tool == "opencode" and not any((args.skills_only, args.helpers_only, args.backup,
                                                args.restore, args.update, args.uninstall)):
            args.theme = input(f"Theme {THEMES} [{args.theme or 'zenburn'}]: ").strip() or args.theme or "zenburn"
            if args.theme not in THEMES:
                parser.error("Unknown theme")
    root = destination(args.tool)
    files = payload(args.tool, args.theme or "zenburn", args.skills_only, args.helpers_only)
    if args.update and not args.theme and (root / "cli.json").exists():
        files.pop(Path("cli.json"), None)
    if Path("opencode.jsonc") in files and not (args.backup or args.uninstall or args.restore or args.skip_existing):
        if os.path.lexists(root / "opencode.json"):
            parser.error("Existing opencode.json. Try --helpers-only.")

    if os.path.lexists(root / "opencode.json") and args.skip_existing:
        files.pop(Path("opencode.jsonc"), None)
    try:
        apply(root, files, args)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
