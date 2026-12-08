#!/usr/bin/env python3
"""One-line SOL lowest-price call for the next 24 hours.

Market read (Dec 8, 2026, ~15:00 UTC): SOL is trading near $59.70, down
about 2% in 24 hours and roughly 17% over the past 7 days. The $60 handle
has broken, today's low so far is about $58.68, Dec 7 bottomed at $58.94,
and the Dec 6 low printed at $56.49. Momentum is still pointing down, so
the call is for one more leg lower overnight, retesting the Dec 6 low.
"""

import os

# The call: one exact number, no range, no hedge.
PREDICTED_LOW_USD = 57.20

LINE = (
    f"${PREDICTED_LOW_USD:.2f} \u2014 $60 broke, SOL down 17% in a week, "
    "so it retests the Dec 6 $56.49 low overnight."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"entry line is {len(text)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
