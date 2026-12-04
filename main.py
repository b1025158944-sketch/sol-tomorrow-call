#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes a single fixed Solana price call for tomorrow (Saturday
2026-12-05) to /output/entry.txt. Fully deterministic, no network,
no dependencies beyond the standard library.

The call was anchored to the real market on Fri 2026-12-04 ~18:45 CST:
SOL $67.31, +3.96% in 24h, 24h range $62.61-$70.68, 7d -8.46%.
"""

import os

CALL = (
    "SOL ends tomorrow at $69-$71, holding today's sharp rebound off the "
    "$62.61 low as dip buyers defend the $63-$65 zone and weekend "
    "short-covering pushes it toward the $70.68 24h high; a daily close "
    "below $64 invalidates the bounce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
