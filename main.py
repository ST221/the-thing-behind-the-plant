"""Wi-Fi Drops at 99 Percent: the router explains itself.

It was introduced as furniture. It says so, says where the download stands, and hands
the rest of the work to the plant.
"""

import os
import sys
from pathlib import Path

LIMIT = 180

EXCUSE = (
    'You told your guests I\'m "the thing behind the plant." '
    "Your download has now reached 99 percent. The plant can do the last one."
)


def faults(line):
    """Everything that would spoil the excuse: the limit, the 99 percent, the plant's two entrances."""
    if not 0 < len(line) <= LIMIT or line != " ".join(line.split()):
        yield f"one clean line of at most {LIMIT} characters is needed, this has {len(line)}"
    if line.count("plant") != 2:
        yield "the plant is insulted by nobody and named twice: once by the owner, once by the router"
    if not line.find("behind the plant") < line.find("99 percent") < line.rfind("The plant"):
        yield "the insult comes first, then the 99 percent, then the handover"
    if not line.endswith("do the last one."):
        yield "the router says nothing more once the plant has the job"


def main():
    wrong = list(faults(EXCUSE))
    if wrong:
        sys.exit("\n".join(wrong))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))
    print(f"99% | {EXCUSE} | {len(EXCUSE)} of {LIMIT}")


if __name__ == "__main__":
    main()
