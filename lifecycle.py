"""Local install ownership and snapshots. Never scan unrelated config files."""
import hashlib
import json
import os
from pathlib import Path
import re
import uuid


def digest(data):
    return hashlib.sha256(data).hexdigest()


def linked(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def state_dir(root):
    base = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    return base / "opencode-setup/installs" / digest(str(root.absolute()).encode())[:20]


def write(path, data, replace=False):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if not replace:
        with path.open("xb") as out:
            out.write(data)
        return
    temp = path.with_name(f".{uuid.uuid4().hex}.tmp")
    write(temp, data)
    temp.replace(path)


def apply(root, files, args):
    state = state_dir(root)
    index = state / "installed.json"
    owned = json.loads(index.read_bytes()) if index.exists() else {}
    wanted = dict(files)
    if args.restore:
        if not re.fullmatch("[a-f0-9]{12}", args.restore):
            raise ValueError("Expected the 12-character backup ID")
        snapshot = state / args.restore
        saved = json.loads((snapshot / "snapshot.json").read_bytes())
        wanted = {}
        for relative in files:
            name = relative.as_posix()
            if name in saved:
                data = None if saved[name] is None else (snapshot / relative).read_bytes()
                if data is not None and digest(data) != saved[name]:
                    raise ValueError(f"Backup content changed: {name}")
                wanted[relative] = data

    before, pending = {}, {}
    for relative, data in sorted(wanted.items()):
        name = relative.as_posix()
        target = root / relative
        if args.uninstall and name not in owned:
            continue
        paths = [target, *target.parents][:len(relative.parts) + 1]
        if any(linked(p) for p in paths):
            if args.skip_existing or args.uninstall:
                print("Skipped link:", target)
                continue
            raise ValueError(f"Review linked path first: {target}")
        if any(p.exists() and not p.is_dir() for p in paths[1:]):
            raise ValueError(f"Not a directory above {target}")
        old = target.read_bytes() if target.exists() else None
        before[relative] = old
        if args.backup:
            continue
        if args.uninstall:
            data = None
        if old == data:
            continue
        if args.restore and data is None and owned.get(name) != digest(old):
            print("Preserved new local file:", target)
            continue
        if old is not None and not args.restore:
            unchanged = owned.get(name) == digest(old)
            if not (unchanged and (args.update or args.uninstall)):
                if args.skip_existing or args.uninstall or args.update:
                    print("Preserved:", target)
                    continue
                raise ValueError(f"Existing file differs: {target}. Merge or use --skip-existing.")
        pending[relative] = data

    for relative, data in pending.items():
        print("Remove" if data is None else "Write", root / relative)
    if args.dry_run or (not pending and not args.backup):
        print(f"{len(pending)} changes in {root}; backup scope: {len(before)} paths")
        return
    if args.interactive and input(f"Proceed in {root}? [y/N] ").lower() != "y":
        return

    if args.backup or args.restore or args.update or args.uninstall:
        snapshot = state / uuid.uuid4().hex[:12]
        snapshot.mkdir(mode=0o700, parents=True)
        contents = {}
        for relative in before if args.backup else pending:
            old = before[relative]
            contents[relative.as_posix()] = None if old is None else digest(old)
            if old is not None:
                write(snapshot / relative, old)
        write(snapshot / "snapshot.json", json.dumps(contents).encode())
        print("Backup:", snapshot.name, snapshot)

    for relative, data in pending.items():
        target = root / relative
        name = relative.as_posix()
        if (target.read_bytes() if target.exists() else None) != before[relative]:
            raise ValueError(f"Changed during installation: {target}")
        if data is None:
            target.unlink()
            owned.pop(name, None)
        else:
            write(target, data, replace=before[relative] is not None)
            if not args.restore or data == files[relative]:
                owned[name] = digest(data)
            else:
                owned.pop(name, None)
        write(index, json.dumps(owned, sort_keys=True).encode(), replace=True)
