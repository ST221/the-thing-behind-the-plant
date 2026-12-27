"""Wi-Fi Drops at 99 Percent: the router explains itself.

Two people keep a small secret from each other. The router carried both copies of it.
"""

import os
import sys
from pathlib import Path

LIMIT = 180

EXCUSE = (
    "I dropped the season finale at 99% because I can't watch you two act surprised again. "
    "You've both seen it. Separately."
)


def faults(line):
    """Everything that would spoil the excuse: the limit, the 99%, the order of the two secrets."""
    if not 0 < len(line) <= LIMIT or line != " ".join(line.split()):
        yield f"one clean line of at most {LIMIT} characters is needed, this has {len(line)}"
    if not line.startswith("I dropped"):
        yield "the router owns up in its first two words"
    if not 0 < line.find("99%") < line.find("surprised") < line.find("both seen it"):
        yield "the 99% must be there and come first, then the acting, then what the router knows"
    if not line.endswith("seen it. Separately.") or line.count("Separately") != 1:
        yield "the last word stands alone, said once, with nothing after it"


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
