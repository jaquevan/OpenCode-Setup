import subprocess
import tempfile
import unittest
from pathlib import Path

import memory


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
