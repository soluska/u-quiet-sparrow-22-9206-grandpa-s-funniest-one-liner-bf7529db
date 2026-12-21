"""Grandpa's Funniest One-Liner.

Why this line is funny: it is written in full caps lock, the way grandpa
texts because he either cannot find the shift key or thinks capital letters
make the message arrive faster. He openly admits he pressed the exact button
he was told never to press -- pure, cheerful defiance. The TV is in Spanish
now, which should be the problem, but instead of asking for help he delivers
the punchline: he does not speak Spanish, yet the weather looks warmer, so
leave it. The accident becomes an upgrade, and grandpa would rather enjoy
the warmer forecast than admit the button won.
"""

import os
from pathlib import Path

LINE = (
    "GRANDPA HERE. I PRESSED THE BUTTON YOU SAID NEVER PRESS. "
    "THE TV IS IN SPANISH NOW. I DON'T SPEAK SPANISH, BUT THE "
    "WEATHER LOOKS WARMER, SO LEAVE IT."
)


def main() -> None:
    # Bounty rules: exactly one line, at most 200 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 200, f"entry is {len(LINE)} characters, limit is 200"

    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
