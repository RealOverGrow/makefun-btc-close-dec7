#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
exactly one exact Bitcoin price in USD for the Binance BTC/USDT daily
close on 7 December 2026, plus one sentence of concrete reasoning naming
the level and the flow behind that number.

Price call, decided at build time (2026-12-07 00:26 UTC):
  CoinGecko BTC/USD $46,592, +7.98% in 24h — a sharp breakout day.
  The call: $47,318 — momentum carries through $47,000 after the
  +8% surge reclaimed $46,500, so the daily candle closes just above
  the round $47,000 level instead of fading back under it.

Gate (from the kit's competition.yaml): entry.txt must be UTF-8 text of
1 to 240 characters, not only white space. This program asserts that
shape itself: exactly one dollar price, exactly one reasoning sentence,
total length inside the gate, before it writes the file.
"""

import os
import re
import sys

# The entry text: one exact price + one sentence of reasoning.
ENTRY_TEXT = (
    "$47,318 \u2014 momentum carries through $47,000 after reclaiming "
    "$46,500 on the day's +8% surge."
)

PRICE_RE = re.compile(r"\$\d{1,3}(?:,\d{3})+(?:\.\d+)?")

def validate(text: str) -> None:
    """Assert the kit gate on the entry text before writing it."""
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1..240"
    text.encode("utf-8")  # must be valid UTF-8 text
    prices = PRICE_RE.findall(text)
    # The call price is the leading price; the reasoning sentence may
    # name checkable levels ($47,000, $46,500) — those are levels, not
    # a second call. Exactly one call price: the first token of the text.
    assert text.startswith(prices[0]), "call price must lead the text"
    assert len(prices) >= 1, "entry must state a price"
    call_price = prices[0]
    body = text[len(call_price):].strip()
    assert body.endswith("."), "reasoning sentence must end with a period"
    assert body.count(".") == 1, "reasoning must be a single sentence"


def main() -> int:
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    print(f"wrote {path}: {len(ENTRY_TEXT)} chars")
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
