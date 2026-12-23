"""Build the offline catalog from public definitions only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "docs/catalog.js"


def render():
    items = []
    for kind, pattern in (("Skill", "skills/*/SKILL.md"), ("Agent", "agents/*.md"),
                          ("Command", "commands/*.md")):
        for path in sorted((ROOT / "opencode").glob(pattern)):
            name = path.parent.name if kind == "Skill" else path.stem
            text = path.read_text(encoding="utf-8").strip()
            if kind == "Command":
                name = "/" + name
                desc = text.splitlines()[0].replace("$ARGUMENTS", "").rstrip(" :")
            else:
                desc = next(line[13:] for line in text.splitlines() if line.startswith("description: "))
                text = text.split("---", 2)[-1].strip()
            items.append(dict(kind=kind, name=name, description=desc, text=text,
                              path=path.relative_to(ROOT).as_posix()))
    return "const helpers = " + json.dumps(items, indent=2) + ";\n"


if __name__ == "__main__":
    OUTPUT.write_text(render(), encoding="utf-8")
