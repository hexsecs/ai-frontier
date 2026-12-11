"""Report archive gaps without blocking new briefings."""
import argparse
import datetime as dt
import re
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]

def audit(root, start, end):
    archive = root / "wiki/briefings"
    index = (archive / "index.md").read_text(encoding="utf-8")
    indexed = set(re.findall(r"(?:\]\(\./|\[\[briefings/)\d{4}/\d{2}/(\d{4}-\d{2}-\d{2})(?:\.md\)|\]\]|\|)", index))
    result = []
    day = start
    while day <= end:
        key = day.isoformat()
        exists = (archive / key[:4] / key[5:7] / (key + ".md")).is_file()
        if not exists or key not in indexed:
            result.append((key, exists, key in indexed))
        day += dt.timedelta(days=1)
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=dt.date.fromisoformat, default=dt.date(2026, 10, 30))
    parser.add_argument("--end", type=dt.date.fromisoformat,
                        default=dt.datetime.now(ZoneInfo("America/Detroit")).date() - dt.timedelta(days=1))
    args = parser.parse_args()
    if args.start > args.end:
        parser.error("start must not follow end")
    gaps = audit(ROOT, args.start, args.end)
    for day, exists, indexed in gaps:
        print(f"{day}: file={'present' if exists else 'missing'}, index={'present' if indexed else 'missing'}")
    print(f"Coverage gaps: {len(gaps)} (advisory)")

if __name__ == "__main__":
    main()
