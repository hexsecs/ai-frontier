import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import verify_briefing_deployment as verifier

LATEST = "2026-12-21"
OLDER = "2026-12-12"
DEPLOYED = "a" * 40
MERGED = "b" * 40


def fixture():
    latest_id = verifier.page_id_for(LATEST)
    older_id = verifier.page_id_for(OLDER)
    return {
        "latest_briefing_id": latest_id,
        "pages": [
            {"id": latest_id, "html": "<h1>Latest</h1>"},
            {"id": older_id, "html": "<h1>Older</h1>"},
            {"id": "briefings/index", "html": (
                f'<a href="#/page/{latest_id}">Latest</a>'
                f'<a href="#/page/{older_id}">Older</a>')},
        ],
    }


def encode(payload):
    return json.dumps(payload, separators=(",", ":")).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class DeploymentReceiptTests(unittest.TestCase):
    def setUp(self):
        self.payload = fixture()
        self.raw = encode(self.payload)
        self.digest = sha(self.raw)

    def receipt(self, raw=None, expected=None, merged=None, day=None):
        return verifier.build_receipt(
            self.raw if raw is None else raw, expected or self.digest, DEPLOYED, merged, day)

    def test_push_or_manual_receipt_binds_actual_build_sha_and_payload(self):
        r = self.receipt()
        self.assertEqual(r["schema_version"], 2)
        self.assertEqual(r["briefing_date"], LATEST)
        self.assertEqual(r["latest_briefing_id"], verifier.page_id_for(LATEST))
        self.assertIsNone(r["merged_commit"])
        self.assertEqual(r["deployed_commit"], DEPLOYED)
        self.assertEqual(r["payload_sha256"], self.digest)
        self.assertEqual(r["build_payload_sha256"], self.digest)
        self.assertEqual(r["payload_size_bytes"], len(self.raw))
        self.assertEqual(r["payload_url"], verifier.URL)
        self.assertTrue(r["verified_at_utc"].endswith("+00:00"))

    def test_controlled_receipt_retains_explicit_older_date_and_merge(self):
        r = self.receipt(merged=MERGED, day=OLDER)
        self.assertEqual(r["briefing_date"], OLDER)
        self.assertEqual(r["merged_commit"], MERGED)
        self.assertEqual(r["deployed_commit"], DEPLOYED)
        self.assertEqual(r["latest_briefing_id"], verifier.page_id_for(LATEST))

    def test_mismatch_rejected_even_if_briefing_is_present(self):
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            self.receipt(raw=self.raw + b"\n")

    def test_latest_identifier_and_archive_must_be_valid_even_with_matching_hash(self):
        for change in ("missing_latest", "bad_path", "duplicate", "no_archive", "empty_html"):
            with self.subTest(change=change):
                payload = fixture()
                if change == "missing_latest":
                    payload["latest_briefing_id"] = None
                elif change == "bad_path":
                    payload["latest_briefing_id"] = "briefings/2025/12/" + LATEST
                elif change == "duplicate":
                    payload["pages"].append(payload["pages"][0])
                elif change == "no_archive":
                    payload["pages"].pop()
                else:
                    payload["pages"][0]["html"] = " "
                raw = encode(payload)
                with self.assertRaises(ValueError):
                    self.receipt(raw=raw, expected=sha(raw))

    def test_missing_requested_older_link_rejected_even_with_matching_hash(self):
        self.payload["pages"][-1]["html"] = f'<a href="#/page/{verifier.page_id_for(LATEST)}">Latest</a>'
        raw = encode(self.payload)
        with self.assertRaisesRegex(ValueError, "Dated briefing"):
            self.receipt(raw=raw, expected=sha(raw), merged=MERGED, day=OLDER)

    def test_date_and_merge_must_be_paired(self):
        for day, merged in ((OLDER, None), (None, MERGED)):
            with self.assertRaises(ValueError):
                self.receipt(merged=merged, day=day)

    def test_invalid_digest_and_commit_rejected(self):
        with self.assertRaises(ValueError):
            self.receipt(expected="a" * 63)
        with self.assertRaises(ValueError):
            verifier.build_receipt(self.raw, self.digest, "not-a-sha")

    def args(self, path):
        return ["--expected-sha256", self.digest, "--deployed-commit", DEPLOYED,
                "--receipt", str(path)]

    def test_retry_stale_then_correct_bytes_writes_receipt(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "receipt.json"
            with patch.object(verifier, "fetch_payload", side_effect=[self.raw + b" ", self.raw]), patch.object(verifier.time, "sleep"):
                verifier.main(self.args(path))
            self.assertEqual(json.loads(path.read_text())["payload_sha256"], self.digest)

    def test_permanent_mismatch_removes_stale_receipt_and_fails(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "receipt.json"
            path.write_text("{}")
            with patch.object(verifier, "fetch_payload", return_value=self.raw + b" "), patch.object(verifier.time, "sleep"):
                with self.assertRaises(SystemExit):
                    verifier.main(self.args(path))
            self.assertFalse(path.exists())

    def test_legacy_presence_only_invocation(self):
        with patch.object(verifier, "fetch_payload", return_value=self.raw):
            verifier.main([LATEST])


if __name__ == "__main__":
    unittest.main()
