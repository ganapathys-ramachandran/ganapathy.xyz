#!/usr/bin/env python3
"""Write the time of publishing into the page: "Last updated 30 December 2026, 1:12 pm UTC".

    python3 tools/stamp.py site/index.html

The deploy workflow runs this on its own copy, so the page in the repository never holds a time that goes stale.
UTC, because the site has no JavaScript to turn it into the reader's own time. Standard library only.
"""

from __future__ import annotations

import re
import sys
from datetime import datetime, timezone
from pathlib import Path

PLACE = re.compile(r'<p class="updated"><!-- updated: .*?--></p>')


def stamp(page: str, now: datetime) -> str:
    utc = now.astimezone(timezone.utc)
    shown = f"{utc.day} {utc:%B %Y}, {utc.hour % 12 or 12}:{utc:%M} {'am' if utc.hour < 12 else 'pm'} UTC"
    page, found = PLACE.subn(f'<p class="updated">Last updated <time datetime="{utc:%Y-%m-%dT%H:%MZ}">{shown}</time></p>', page)
    if found != 1:
        raise SystemExit(f"expected one place for the time of publishing, found {found}")
    return page


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    path.write_text(stamp(path.read_text(encoding="utf-8"), datetime.now(timezone.utc)), encoding="utf-8")
