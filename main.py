"""Christmas Day Bitcoin forecast entry.

Writes one deterministic English analysis to /output/entry.txt.
Standard library only.
"""

import os
from pathlib import Path


ENTRY_TEXT = (
    "This was capitulation, not a buyer-confirmed bottom. Bitcoin fell "
    "to $40,833 on 5 December, its lowest since January 2024, then "
    "rebounded 6.86% to $47,171 by 03:55 UTC on 7 December. That bounce "
    "says forced sellers thinned; it does not say new demand arrived. "
    "U.S. spot ETFs lost $535.7 million on 4 December and $1.799 billion "
    "over 30 November-4 December, while holding about 1.24 million "
    "BTC. With post-halving issuance near 450 BTC a day, supply is not "
    "the pressure: the missing ETF bid is. I assume outflows slow "
    "without flipping to sustained inflows, and no macro shock forces "
    "another liquidation leg. A renewed ETF outflow day above $500 "
    "million, or a close below $40,833, would prove this wrong. "
    "Christmas Day 2026 call: $52,000, range $48,000-$56,000, "
    "45% confidence."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
