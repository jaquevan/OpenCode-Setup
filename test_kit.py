import subprocess
import json
import tempfile
import unittest
from pathlib import Path

import memory

SOURCE = Path(__file__).parent / "opencode"


class CatalogTests(unittest.TestCase):
    def test_definitions(self):
        for name in ("cli.json", "opencode.jsonc"):
            self.assertIsInstance(json.loads((SOURCE / name).read_bytes()), dict)
        for skill in SOURCE.glob("skills/*/SKILL.md"):
            _, header, body = skill.read_text(encoding="utf-8").split("---", 2)
            self.assertIn(f"name: {skill.parent.name}\n", header)
            self.assertIn("description: ", header)
            self.assertTrue(body.strip())
        primary = (SOURCE / "agents/personal-orchestrator.md").read_text(encoding="utf-8")
        for agent in SOURCE.glob("agents/*.md"):
            if agent.stem != "personal-orchestrator":
                self.assertIn(f'resource: "{agent.stem}", effect: allow', primary)
                self.assertIn("mode: subagent", agent.read_text(encoding="utf-8"))


class MemoryTests(unittest.TestCase):
    def test_ignored_and_repeatable(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run(["git", "init", "-q", folder], check=True)
            root = memory.initialize(folder)
            self.assertEqual(len(list(root.glob("*.md"))), 6)
            (root / "NEXT.md").write_text("keep me")
            memory.initialize(folder)
            self.assertEqual((root / "NEXT.md").read_text(), "keep me")
            self.assertFalse(subprocess.check_output(["git", "-C", folder, "status", "--porcelain"]))
            subprocess.run(["git", "-C", folder, "add", "-f", ".ai/NEXT.md"], check=True)
            with self.assertRaises(ValueError):
                memory.initialize(folder)
