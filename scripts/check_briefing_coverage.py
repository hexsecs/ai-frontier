"""Report archive gaps without blocking new briefings."""
import argparse
import datetime as dt
import re
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path("wiki/briefings")
ENTRY = re.compile(
    r"^\s*[-*+]\s+(?:\[[^\]\n]+\]\(\./(\d{4}/\d{2}/\d{4}-\d{2}-\d{2})\.md\)"
    r"|\[\[briefings/(\d{4}/\d{2}/\d{4}-\d{2}-\d{2})(?:\|[^\]\n]+)?\]\])"
    r"(?=\s|$)"
)


def page_id(day):
    key = day.isoformat()
    return f"briefings/{key[:4]}/{key[5:7]}/{key}"


def archive_dates(root):
    text = (root / ARCHIVE / "index.md").read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    dates = set()
    fence = None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            ticks, rest = marker.groups()
            if fence is None:
                fence = ticks
            elif ticks[0] == fence[0] and len(ticks) >= len(fence) and not rest.strip():
                fence = None
            continue
        if fence:
            continue
        match = ENTRY.match(line)
        if not match:
            continue
        path = match[1] or match[2]
        try:
            day = dt.date.fromisoformat(path.rsplit("/", 1)[1])
        except ValueError:
            continue
        if page_id(day) == f"briefings/{path}":
            dates.add(day)
    return dates


def latest_archived_briefing(root, rendered_ids):
    """Return the newest dated archive entry backed by a rendered briefing."""
    return next((pid for day in sorted(archive_dates(root), reverse=True)
                 if (pid := page_id(day)) in rendered_ids), None)


def audit(root, start, end):
    dates = archive_dates(root)
    result = []
    day = start
    while day <= end:
        exists = (root / "wiki" / (page_id(day) + ".md")).is_file()
        if not exists or day not in dates:
            result.append((day.isoformat(), exists, day in dates))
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
    for day, exists, indexed in (gaps := audit(ROOT, args.start, args.end)):
        print(f"{day}: file={'present' if exists else 'missing'}, index={'present' if indexed else 'missing'}")
    print(f"Coverage gaps: {len(gaps)} (advisory)")


if __name__ == "__main__":
    main()
