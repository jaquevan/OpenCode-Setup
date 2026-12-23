import subprocess
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import memory
import install
import lifecycle
import catalog

SOURCE = Path(__file__).parent / "opencode"


class LifecycleTests(unittest.TestCase):
    def test_update_remove_restore(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, XDG_CONFIG_HOME=tmp, XDG_STATE_HOME=tmp)
            root = Path(tmp) / "opencode"

            def run(*args):
                return subprocess.run([sys.executable, "install.py", *args], env=env,
                                      capture_output=True, text=True, check=True).stdout

            run("system")
            local = root / "AGENTS.md"
            local.write_text("custom")
            backup = run("--backup").split("Backup: ")[1].split()[0]
            local.write_text("other")
            run("--update")
            self.assertEqual(local.read_text(), "other")
            self.assertEqual(json.loads((root / "cli.json").read_bytes())["theme"]["name"], "system")
            run("--restore", backup)
            self.assertEqual(local.read_text(), "custom")
            run("--update", "tokyonight")
            self.assertEqual(json.loads((root / "cli.json").read_bytes())["theme"]["name"], "tokyonight")
            run("--uninstall")
            self.assertEqual(local.read_text(), "custom")
            self.assertFalse((root / "cli.json").exists())

    def test_sandbox(self):
        self.assertNotEqual(lifecycle.state_dir(Path("one")), lifecycle.state_dir(Path("two")))


class CatalogTests(unittest.TestCase):
    def test_published_catalog(self):
        self.assertEqual(catalog.OUTPUT.read_text(encoding="utf-8"), catalog.render(),
                         "Regenerate with python catalog.py")

    def test_adapters(self):
        for tool in install.TOOLS:
            files = install.payload(tool, "zenburn", False, False)
            self.assertIn(Path("skills/resume/SKILL.md"), files)
            if tool == "opencode":
                self.assertIn(Path("commands/teach.md"), files)
            else:
                self.assertTrue(all(p.parts[0] == "skills" for p in files))
                self.assertNotIn(b"$ARGUMENTS", files[Path("skills/workspace-teach/SKILL.md")])

    def test_commands(self):
        commands = {p.stem for p in SOURCE.glob("commands/*.md")}
        required = "focus teach pair normal challenge caveman new-project prototype refactor test document commit release deploy"
        self.assertTrue(set(required.split()) <= commands)
        for path in SOURCE.glob("commands/*.md"):
            self.assertIn("$ARGUMENTS", path.read_text(encoding="utf-8"))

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
