#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes exactly one deadpan confession line to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Every night at 11:58, I freeze your Netflix romance right before the kiss because it's the only time you look at me and say, \"Baby, please.\""


def main() -> None:
    assert LINE and LINE == LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
