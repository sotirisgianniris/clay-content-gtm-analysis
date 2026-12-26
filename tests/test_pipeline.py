"""Offline checks for the sample pipeline. Run: python3 -m unittest discover -s tests -v"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(*args):
    return subprocess.run([PY, *args], cwd=ROOT, capture_output=True, text=True)


class SamplePipeline(unittest.TestCase):
    def test_prepare_join(self):
        result = run("pipeline/classify-posts.py", "prepare-corpus", "--sample")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = json.loads((ROOT / "work" / "sample-corpus-input.json").read_text())
        self.assertEqual(len(rows), 8)
        by_id = {r["id"]: r for r in rows}
        self.assertIn("Step 1", by_id["s003"]["attachment_text"])
        self.assertEqual(by_id["s002"]["attachment_text"], "Cost per enriched lead: -41%")
        self.assertEqual(by_id["s003"]["format"], "carousel")
        self.assertEqual(by_id["s005"]["format"], "video")

    def test_validate_fixture(self):
        run("pipeline/classify-posts.py", "prepare-corpus", "--sample")
        result = run("pipeline/classify-posts.py", "validate-output", "--sample")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("problems: 0", result.stdout)

    def test_clean_removes_empty_and_group_rows(self):
        run("pipeline/classify-posts.py", "prepare-corpus", "--sample")
        (ROOT / "work").mkdir(exist_ok=True)
        fixture = (ROOT / "data" / "sample" / "classified-corpus-output.json").read_text()
        (ROOT / "work" / "sample-classified-corpus-output.json").write_text(fixture)
        result = run("pipeline/clean-corpus.py", "--sample")
        self.assertEqual(result.returncode, 0, result.stderr)
        cleaned = json.loads((ROOT / "work" / "sample-posts-clean.json").read_text())
        self.assertEqual({r["id"] for r in cleaned}, {"s001", "s002", "s003", "s004", "s005", "s008"})
        self.assertTrue(all(r["language"] in {"en"} for r in cleaned))

    def test_explorer_export_is_anonymous(self):
        self.test_clean_removes_empty_and_group_rows()
        result = run("pipeline/build_explorer_data.py", "work/sample-posts-clean.json", "--sample", "-o", "work/sample-explorer-data.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        text = (ROOT / "work" / "sample-explorer-data.json").read_text()
        self.assertNotIn("Creator", text)
        self.assertNotIn("example.com", text)
        self.assertEqual(json.loads(text)["meta"]["posts"], 6)


if __name__ == "__main__":
    unittest.main()
