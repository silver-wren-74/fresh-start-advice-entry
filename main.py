#!/usr/bin/env python3
"""One line of advice for someone starting over.

Writes a single line of actionable, warm advice (<=120 characters)
to /output/entry.txt for the make.fun competition
"One Line, Anyone: Advice for a Fresh Start".
"""

import os

LINE = (
    "Pack one bag tonight, call the friend who still believes in you, "
    "and start again tomorrow before doubt wakes up."
)


def main() -> None:
    # The gate allows 1 to 120 characters; refuse to emit an invalid line.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
