import datetime as dt
import tempfile
import unittest
from pathlib import Path
from scripts.check_briefing_coverage import audit

class CoverageTests(unittest.TestCase):
    def test_gaps(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / "wiki/briefings"
            folder = archive / "2026/12"
            folder.mkdir(parents=True)
            (archive / "index.md").write_text(
                "- [[briefings/2026/12/2026-12-01|Dec 1]]\n"
                "- [Dec 2](./2026/12/2026-12-02.md)\n", encoding="utf-8")
            for day in (1, 3):
                (folder / f"2026-12-0{day}.md").write_text("brief", encoding="utf-8")
            self.assertEqual(audit(root, dt.date(2026,12,1), dt.date(2026,12,4)), [
                ("2026-12-02", False, True),
                ("2026-12-03", True, False),
                ("2026-12-04", False, False)])
