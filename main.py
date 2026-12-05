#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The call: BTC closes 7 December at $45,417 — an oversold bounce that
retests but stalls just under the $45,500 Dec 4 close breakdown level,
after the Dec 5 crash flushed ~$3.79B of liquidations and drove BTC
from $52,853 down toward $40,811.
"""

import os
import re

ENTRY_TEXT = (
    "Bitcoin closes 7 December at $45,417. "
    "The oversold bounce stalls just under the 45,500 Dec 4 close breakdown "
    "level, where sellers defend the level after the 3.79 billion dollar "
    "liquidation flush and cap the recovery."
)


def main() -> None:
    # Gate self-check: 1-240 chars, not only whitespace, exactly one
    # dollar-denominated price figure (the call itself).
    assert 1 <= len(ENTRY_TEXT) <= 240, f"entry is {len(ENTRY_TEXT)} chars"
    assert ENTRY_TEXT.strip(), "entry is only whitespace"
    dollar_amounts = re.findall(r"\$[0-9][0-9,]*", ENTRY_TEXT)
    assert len(dollar_amounts) == 1, f"expected 1 price, got {dollar_amounts}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
