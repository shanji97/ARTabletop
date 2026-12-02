"""Check the archived entry point without NumPy, Unity, cameras or TCP devices."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
ARCHIVE = ROOT / "archive/eight-ball"


class LegacyArchiveTests(unittest.TestCase):
    def test_move_preserves_the_frozen_source_content(self):
        manifest = json.loads((ARCHIVE / "manifest.json").read_text(encoding="utf-8"))
        for move in manifest["moves"]:
            with self.subTest(path=move["from"]):
                self.assertFalse((ROOT / move["from"]).exists())
                source = (ROOT / move["to"]).read_bytes().replace(b"\r\n", b"\n")
                self.assertEqual(hashlib.sha256(source).hexdigest(), move["normalized_sha256"])

    def test_demo_can_be_listed_from_another_directory_without_runtime_imports(self):
        with tempfile.TemporaryDirectory() as working:
            result = subprocess.run(
                [sys.executable, "-B", "-S", str(ARCHIVE / "demo.py"), "--list"],
                cwd=working, capture_output=True, text=True, timeout=10, check=True,
            )
        self.assertIn("synth_test", result.stdout.splitlines())
        self.assertIn("build_issue_83_middle_lower_pocket_block", result.stdout.splitlines())
        self.assertEqual(result.stderr, "")
