#!/usr/bin/env python3
"""Write one funny late excuse (1-200 chars) to entry.txt in the output dir.

The joke is a two-beat reframe: a pigeon treats a croissant like a legal
claim (setup: retained counsel), and the narrator pays to make it go away
(kicker: settled out of court for half). Specific, quotable, no cliches.
"""
import os

LINE = "Sorry I'm late — a pigeon eyed my croissant like it had retained counsel, so I settled out of court for half."


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line must be 1-200 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
