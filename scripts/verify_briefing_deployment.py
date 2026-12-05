"""Confirm the dated briefing and archive route in the live GitHub Pages data."""
import datetime as dt
import json
import sys
import time
from urllib.request import Request, urlopen

URL = "https://hexsecs.github.io/ai-frontier/data.json"


def verify(payload, day):
    date = dt.date.fromisoformat(day)
    if date.isoformat() != day:
        raise ValueError("Expected canonical date")
    page_id = f"briefings/{day[:4]}/{day[5:7]}/{day}"
    pages = payload["pages"]
    dated = [p for p in pages if p["id"] == page_id]
    archive = [p for p in pages if p["id"] == "briefings/index"]
    return (len(dated) == len(archive) == 1 and bool(dated[0]["html"].strip())
            and f'href="#/page/{page_id}"' in archive[0]["html"])


def main(day):
    for attempt in range(12):
        try:
            request = Request(f"{URL}?verify={time.time_ns()}",
                              headers={"Cache-Control": "no-cache"})
            with urlopen(request, timeout=10) as response:
                payload = json.load(response)
            if verify(payload, day):
                print(f"Published briefing and archive link verified for {day}")
                return
            print(f"Attempt {attempt + 1}: dated briefing or archive link not live", flush=True)
        except (OSError, ValueError, KeyError) as error:
            print(f"Attempt {attempt + 1}: {error}", flush=True)
        if attempt < 11:
            time.sleep(20)
    sys.exit("Could not verify publication in the public Pages payload")


if __name__ == "__main__":
    main(sys.argv[1])
