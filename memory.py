"""Initialize a private, local notebook in a Git working tree."""
import argparse
from pathlib import Path
import subprocess

PAGES = {
    "CONTEXT": "Goal, audience, constraints and how to run the project",
    "DECISIONS": "Date · choice · rationale · alternatives",
    "ROADMAP": "Current milestone · acceptance criteria · later milestones",
    "NEXT": "One next action · expected result · blocker",
    "PARKING-LOT": "Ideas to revisit after the current milestone",
    "SESSION": "Date · branch and commit · progress · checks · unfinished work",
}


def initialize(path):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(path), *args], text=True).strip()

    root = Path(git("rev-parse", "--show-toplevel"))
    notebook = root / ".ai"
    if git("ls-files", "--", ":/.ai") or notebook.is_symlink():
        raise ValueError("Refusing tracked or linked .ai content")
    if notebook.exists() and not (notebook / ".workspace-memory").is_file():
        raise ValueError("Existing .ai folder is not managed by this kit")
    exclude = Path(git("rev-parse", "--path-format=absolute", "--git-path", "info/exclude"))
    exclude.parent.mkdir(parents=True, exist_ok=True)
    if not exclude.exists() or b"/.ai/" not in exclude.read_bytes().splitlines():
        with exclude.open("ab") as out:
            out.write(b"\n/.ai/\n")
    for name in PAGES:
        if not git("check-ignore", "--", str(notebook / f"{name}.md")):
            raise ValueError("Git is not ignoring the notebook")
    notebook.mkdir(mode=0o700, exist_ok=True)
    marker = notebook / ".workspace-memory"
    if not marker.exists():
        marker.touch(exist_ok=False)
    for name, hint in PAGES.items():
        page = notebook / f"{name}.md"
        if not page.exists():
            with page.open("x", encoding="utf-8") as out:
                out.write(f"# {name}\n\n<!-- {hint} -->\n")
    return notebook


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", default=".")
    try:
        print(initialize(parser.parse_args().project))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
