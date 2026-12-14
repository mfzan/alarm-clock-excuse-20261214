#!/usr/bin/env python3
"""Write the alarm clock's excuse: a tiny union negotiation at dawn.

The clock is not broken and it did not oversleep. It organized. With
the snooze button as its only coworker, it held a vote, remembered
being thrown at the wall, and quietly chose self-preservation.
"""

import os
import sys

# One line, in the clock's own voice. The specific minute, the lopsided
# vote, and the wall are the evidence; the final clause reframes what
# looked like mercy as plain self-defense.
EXCUSE = (
    "I unionized with your snooze button at 6:59 and we voted 2-0 not "
    "to wake you \u2014 last time I did my job, you threw me at the wall, "
    "so this wasn't mercy, it was self-defense."
)

LIMIT = 200


def main() -> int:
    if "\n" in EXCUSE or not EXCUSE.strip():
        print("excuse must be a single non-empty line", file=sys.stderr)
        return 1
    if len(EXCUSE) > LIMIT:
        print(f"excuse is {len(EXCUSE)} chars, limit is {LIMIT}", file=sys.stderr)
        return 1
    if not EXCUSE.endswith("."):
        # The punchline needs its full stop; a trailing fragment would
        # read like the clock got unplugged mid-sentence.
        print("excuse must end with a full stop", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    # The grader reads as a different user, so make the file readable.
    # Deliberately leave the directory itself untouched.
    os.chmod(out_path, 0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
