"""Wi-Fi Drops at 99 Percent: the router explains itself.

It was introduced as furniture. It says so, says where the download stands, and hands
the rest of the work to the plant.
"""

import os
from pathlib import Path

EXCUSE = (
    'You told your guests I\'m "the thing behind the plant." '
    "Your download has now reached 99 percent. The plant can do the last one."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(EXCUSE, encoding="utf-8")
