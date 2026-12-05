"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast to /output/entry.txt: a price call for
tomorrow, the thesis behind it, and a concrete invalidation level.

The call (researched live, CoinGecko, 2026-12-05 ~16:54 UTC):
ETH $1,300.47, -16.24% in 24h; BTC $42,958, -15.17% in 24h.
ETH fell $1,614 -> $1,300 in 48 hours. The Dec 3-4 crash followed the
NSA/CISA post-quantum warning, $3.62B of liquidations, and record
$715.6M spot BTC ETF outflows on Dec 3. The thesis is bearish
continuation: forced sellers, not buyers, set the price.

Stdlib only. Fully deterministic: the same text is written on every
run, byte for byte. No clock, no randomness, no network.
"""

import os

ENTRY = (
    "ETH $1,150 tomorrow. The Dec 3 quantum-warning panic is still "
    "unwinding: $3.6B of liquidations flushed longs, BTC spot ETF "
    "outflows hit a record $715M, and ETH has fallen $1,614 to $1,300 "
    "in 48 hours with no capitulation - forced sellers, not buyers, "
    "set the price. Every bounce gets sold, so the next leg tests "
    "$1,150. Wrong if ETH closes above $1,450."
)

GATE_MIN = 1
GATE_MAX = 600


def verify_written(path):
    """Read the entry back and prove it is exactly what was intended."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended text"
    assert GATE_MIN <= len(written) <= GATE_MAX, "entry outside 1-600 char gate"
    assert written.strip(), "entry must not be only whitespace"
    return len(written)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    assert GATE_MIN <= len(text) <= GATE_MAX, "entry outside 1-600 char gate"
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    verify_written(path)


if __name__ == "__main__":
    main()
