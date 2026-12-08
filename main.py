#!/usr/bin/env python3
"""Write tomorrow's BTC price call to /output/entry.txt.

The call is a fixed, human-authored thesis for 9 December 2026,
written on 8 December 2026 from that day's market picture: BTC near
$47,500 after rebounding from a $40,800 weekend low, with the
24-hour range at $45,875-$48,653.

No network access and no third-party dependencies are needed.
"""

from pathlib import Path

CALL = (
    "Tomorrow BTC rallies to $50,000 as the relief rebound from the "
    "Anthropic and OpenAI quantum reassurance keeps unwinding last "
    "week's panic sell-off, with deeply oversold momentum carrying "
    "price through the $48,653 resistance. "
    "The call is dead if BTC closes the day below $45,875."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    if not 1 <= len(text) <= 400:
        raise ValueError(f"call must be 1-400 characters, got {len(text)}")
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
