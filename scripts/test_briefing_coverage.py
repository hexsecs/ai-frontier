import datetime as dt
import tempfile
import unittest
from pathlib import Path

from scripts.check_briefing_coverage import archive_dates, audit, latest_archived_briefing


class CoverageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.archive = self.root / "wiki/briefings"
        self.folder = self.archive / "2026/12"
        self.folder.mkdir(parents=True)

    def index(self, entries):
        (self.archive / "index.md").write_text(entries, encoding="utf-8")

    def test_gaps(self):
        self.index("- [[briefings/2026/12/2026-12-01|Dec 1]]\n"
                   "- [Dec 2](./2026/12/2026-12-02.md)\n")
        for day in (1, 3):
            (self.folder / f"2026-12-0{day}.md").write_text("brief", encoding="utf-8")
        self.assertEqual(audit(self.root, dt.date(2026, 12, 1), dt.date(2026, 12, 4)), [
            ("2026-12-02", False, True),
            ("2026-12-03", True, False),
            ("2026-12-04", False, False)])

    def test_index_dates_use_exact_valid_paths_not_comments_or_examples(self):
        self.index("- [Dec 2](./2026/11/2026-12-02.md)\n"
                   "- [[briefings/2026/12/2026-12-32]]\n"
                   "<!--\n- [[briefings/2026/12/2026-12-03]]\n-->\n"
                   "```md\n- [[briefings/2026/12/2026-12-04]]\n```\n"
                   "- [[briefings/2026/12/2026-12-01]] — real entry\n")
        self.assertEqual(archive_dates(self.root), {dt.date(2026, 12, 1)})

    def test_latest_requires_both_archive_entry_and_rendered_page(self):
        self.index("- [Dec 5](./2026/12/2026-12-05.md)\n"
                   "- [[briefings/2026/12/2026-12-08]]\n"
                   "- [[briefings/2026/12/2026-12-01]]\n")
        rendered = {"briefings/2026/12/2026-12-05", "briefings/2026/12/2026-12-07",
                    "briefings/2026/12/2026-12-01"}
        self.assertEqual(latest_archived_briefing(self.root, rendered),
                         "briefings/2026/12/2026-12-05")
        self.assertIsNone(latest_archived_briefing(self.root, set()))
