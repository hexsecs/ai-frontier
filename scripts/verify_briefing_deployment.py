"""Verify the published Pages payload and optionally issue a build-bound receipt."""
import argparse
import datetime as dt
import hashlib
import json
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

SITE_URL = "https://hexsecs.github.io/ai-frontier/"
URL = SITE_URL + "data.json"


def page_id_for(day):
    date = dt.date.fromisoformat(day)
    if date.isoformat() != day:
        raise ValueError("Expected canonical date")
    return f"briefings/{day[:4]}/{day[5:7]}/{day}"


def verify(payload, day):
    page_id = page_id_for(day)
    pages = payload["pages"]
    dated = [p for p in pages if p["id"] == page_id]
    archive = [p for p in pages if p["id"] == "briefings/index"]
    return (len(dated) == len(archive) == 1 and bool(dated[0]["html"].strip())
            and f'href="#/page/{page_id}"' in archive[0]["html"])


def build_receipt(raw, expected_sha256, deployed_commit, merged_commit=None, day=None):
    """Accept only exact build bytes with a valid latest (and requested) briefing."""
    if not re.fullmatch(r"[0-9a-f]{64}", expected_sha256):
        raise ValueError("Expected a full lowercase SHA-256 digest")
    if not re.fullmatch(r"[0-9a-f]{40}", deployed_commit):
        raise ValueError("Expected a full deployed commit SHA")
    if merged_commit and not re.fullmatch(r"[0-9a-f]{40}", merged_commit):
        raise ValueError("Expected a full merged commit SHA")
    if bool(merged_commit) != bool(day):
        raise ValueError("A controlled publication requires both merge SHA and date")

    actual_sha256 = hashlib.sha256(raw).hexdigest()
    if actual_sha256 != expected_sha256:
        raise ValueError(f"Payload SHA-256 mismatch: expected {expected_sha256}, got {actual_sha256}")

    payload = json.loads(raw)
    latest_id = payload["latest_briefing_id"]
    if not isinstance(latest_id, str):
        raise ValueError("Missing latest briefing identifier")
    latest_day = latest_id.rsplit("/", 1)[-1]
    if page_id_for(latest_day) != latest_id or not verify(payload, latest_day):
        raise ValueError("Latest briefing or archive link is invalid")
    briefing_day = day or latest_day
    if not verify(payload, briefing_day):
        raise ValueError(f"Dated briefing or archive link not live: {briefing_day}")

    return {
        "schema_version": 2,
        "briefing_date": briefing_day,
        "latest_briefing_id": latest_id,
        "merged_commit": merged_commit or None,
        "deployed_commit": deployed_commit,
        "verified_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "site_url": SITE_URL,
        "payload_url": URL,
        "build_payload_sha256": expected_sha256,
        "payload_sha256": actual_sha256,
        "payload_size_bytes": len(raw),
        "verification": "exact build payload bytes, latest briefing and requested archive links verified",
    }


def fetch_payload():
    request = Request(f"{URL}?verify={time.time_ns()}",
                      headers={"Cache-Control": "no-cache", "Accept-Encoding": "identity"})
    with urlopen(request, timeout=10) as response:
        return response.read()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", nargs="?", help="Explicit controlled-publication date, or legacy presence-only check")
    parser.add_argument("--expected-sha256")
    parser.add_argument("--deployed-commit")
    parser.add_argument("--merged-commit")
    parser.add_argument("--receipt", type=Path)
    args = parser.parse_args(argv)
    bound = any(value is not None for value in
                (args.expected_sha256, args.deployed_commit, args.merged_commit, args.receipt))
    if bound and not all((args.expected_sha256, args.deployed_commit, args.receipt)):
        parser.error("A build-bound check requires --expected-sha256, --deployed-commit and --receipt")
    if not bound and not args.day:
        parser.error("A presence-only check requires a date")
    if bound:
        if bool(args.day) != bool(args.merged_commit):
            parser.error("Provide both date and --merged-commit for controlled publication")
        if not re.fullmatch(r"[0-9a-f]{64}", args.expected_sha256):
            parser.error("Invalid expected SHA-256")
        for commit in (args.deployed_commit, args.merged_commit):
            if commit and not re.fullmatch(r"[0-9a-f]{40}", commit):
                parser.error("Invalid commit SHA")
        # A failed retry must not leave a pre-existing receipt available to upload.
        args.receipt.unlink(missing_ok=True)
    if args.day:
        page_id_for(args.day)

    for attempt in range(12):
        try:
            raw = fetch_payload()
            if bound:
                receipt = build_receipt(raw, args.expected_sha256, args.deployed_commit,
                                        args.merged_commit, args.day)
            elif not verify(json.loads(raw), args.day):
                raise ValueError("Dated briefing or archive link not live")
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            print(f"Attempt {attempt + 1}: {error}", flush=True)
            if attempt < 11:
                time.sleep(20)
            continue

        if bound:
            args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
            print(f"Verified exact payload SHA-256 {receipt['payload_sha256']} for {receipt['briefing_date']}")
        else:
            print(f"Published briefing and archive link verified for {args.day}")
        return
    raise SystemExit("Could not verify publication in the public Pages payload")


if __name__ == "__main__":
    main()
