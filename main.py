"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character forecast to /output/entry.txt:
one specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 Dec 2026,
plus the reasoning behind that number.

The call (researched 4 Dec 2026, ~03:50 UTC, BTC ~$52,800):
the NSA quantum-warning headline broke the $57,748 neckline and
flushed BTC from $59,500 to $50,903 on 3 Dec, with $2.6B liquidated.
Price now sits below its ~$52,860 realized price (first touch since
March 2023), and the ten-week base's measured move (neckline $57,748
minus the $9,500 base height) targets $48,248-$49,242, so the call
sits inside that zone. Invalidation: a close above $55,500, the prior
consolidation area, would break the bearish structure.
"""

ENTRY = (
    "BTC $48,800 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "The NSA quantum warning broke the $57,748 neckline and flushed "
    "BTC $59,500 to $50,903 on 3 Dec, $2.6B liquidated; "
    "now below its $52,860 realized price, the measured "
    "move targets $48,248-$49,242. "
    "Wrong on a close above $55,500."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 280, f"entry is {len(text)} chars, over 280"
    assert all(ord(ch) < 128 for ch in text), "entry must be plain ASCII"
    import os

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
