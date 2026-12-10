#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one single-sentence BTC/USD close call for tomorrow to
/output/entry.txt. The call: BTC closes at $51,000, driven by spot ETF
inflows topping $900M and the break above $50,000 triggering momentum
buyers chasing the year-end rally. Anchored on the real BTC price at
08:17 +07 10/12/2026: $49,620 (+4.48% in 24h, CoinGecko).
"""

import os

ENTRY = (
    "BTC closes tomorrow at $51,000 as spot ETF inflows top $900M and "
    "the break above $50,000 triggers momentum buyers chasing the "
    "year-end rally."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: 1-160 chars, exactly one sentence, not only whitespace.
    # The 141-char call leaves headroom under the 160-char cap, so the
    # trailing newline in the file still keeps the file within the gate.
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
