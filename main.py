#!/usr/bin/env python3
"""Text From Dad: print one dad text reply (<=160 chars).

Chosen from 7 scored candidates (see NOTES.md): pride instantly derailed
by unsolicited tire advice, with the reveal that Dad inspects every photo.
"""
import os

LINE = "Proud of you, kiddo. Now air up that left rear tire, it's low in every photo you post. -Dad"


def main() -> None:
    assert 1 <= len(LINE) <= 160
    print(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
