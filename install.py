"""Install a reviewed set of OpenCode files without replacing local settings."""
import argparse
import json
import os
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "opencode"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", nargs="?", default="zenburn",
                        choices=["zenburn", "tokyonight", "opencode", "system"])
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--skills-only", action="store_true")
    group.add_argument("--helpers-only", action="store_true", help="Skills and agents only")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "opencode"
    files = list(SOURCE.glob("skills/*/SKILL.md"))
    if not args.skills_only:
        files.extend(SOURCE.glob("agents/*.md"))
        files.extend(SOURCE.glob("commands/*.md"))
    if not (args.skills_only or args.helpers_only):
        files.extend(SOURCE / name for name in ("AGENTS.md", "cli.json", "opencode.jsonc"))
        if os.path.lexists(root / "opencode.json"):
            parser.error("Existing opencode.json. Try --helpers-only.")

    pending = {}
    for source in sorted(files):
        target = root / source.relative_to(SOURCE)
        for folder in target.parents:
            if folder.is_symlink() or getattr(folder, "is_junction", lambda: False)():
                parser.error(f"Review linked directory first: {folder}")
            if folder.exists() and not folder.is_dir():
                parser.error(f"Not a directory: {folder}")
            if folder == root:
                break
        data = source.read_bytes()
        if source.name in ("cli.json", "opencode.jsonc"):
            config = json.loads(data)
            if source.name == "cli.json":
                config["theme"]["name"] = args.theme
            elif os.name == "nt" or not shutil.which("zsh"):
                config.pop("shell", None)
            data = (json.dumps(config, indent=2) + "\n").encode()
        if os.path.lexists(target):
            if not target.is_symlink() and target.is_file() and target.read_bytes() == data:
                continue
            parser.error(f"Existing settings differ: {target}. Back up and merge manually.")
        pending[target] = data

    for target, data in pending.items():
        print(target)
        if not args.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as out:
                out.write(data)
    print(f"{len(pending)} files {'planned' if args.dry_run else 'installed'} in {root}")


if __name__ == "__main__":
    main()
