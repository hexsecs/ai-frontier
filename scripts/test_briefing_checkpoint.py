import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.briefing_checkpoint import advance, briefing_path, missing_dates

class CheckpointTests(unittest.TestCase):
    def test_missing_predecessor(self):
        with self.assertRaises(ValueError):
            advance({}, "merge", {"head":"a","commit":"b"})
    def test_stale_head(self):
        state = {"research":{}, "briefing":{}, "ingestion":{}, "pr":{"head":"a"}}
        with self.assertRaises(ValueError):
            advance(state, "validation", {"head":"b","checks":{"lint":"success"}})
    def test_rewind(self):
        self.assertEqual(advance({"research":{"sources":["old"]},"briefing":{}}, "research", {"sources":["new"]}), {"research":{"sources":["new"]}})

    def test_missing_dates_use_canonical_files_and_cross_month_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = dt.date(2026, 11, 29)
            archived = briefing_path(root, first)
            archived.parent.mkdir(parents=True)
            archived.write_text("briefing")
            (root / "index.md").write_text("2026-11-30")
            self.assertEqual(missing_dates(root, first, dt.date(2026, 12, 1)),
                             ["2026-11-30", "2026-12-01"])

    def test_checkpoint_resumes_after_runner_process_exits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence = root / "evidence.json"
            evidence.write_text(json.dumps({"sources": ["example-source-id"]}))
            script = Path(__file__).with_name("briefing_checkpoint.py")
            cmd = [sys.executable, str(script), "--root", str(root),
                   "--date", "2026-11-25"]
            subprocess.run(cmd + ["--stage", "research", "--evidence", str(evidence)],
                           check=True, capture_output=True)
            resumed = json.loads(subprocess.check_output(cmd))
            self.assertEqual(resumed["next"], "briefing")
            self.assertEqual(resumed["state"]["research"]["sources"], ["example-source-id"])
