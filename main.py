"""Write one cold-email subject-line formula plus a filled example.

The entry is deliberately short: a busy stranger should grasp the offer
at a glance, and a sender should be able to refill the same slots for a
different recipient without rewriting the line.
"""

import os
import stat
from pathlib import Path

# Revision: a named trigger event earns the open better than a bare claim,
# because it proves the sender noticed something real about the recipient.
# The outcome slot stays numeric so the promise can be checked, and the
# timeframe keeps it bounded instead of sounding like hype.
ENTRY = (
    "Formula: [Name], saw [trigger event] — [number] more [outcome] "
    "in [days]?\n"
    "Example: Maya, saw Northwind hiring six AEs — 14 more demo bookings "
    "in 30 days?"
)


def main() -> int:
    words = ENTRY.replace("\n", " ").split()
    assert len(words) < 40, f"entry has {len(words)} words, limit is under 40"
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)

    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    print(ENTRY)
    print(f"({len(words)} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
