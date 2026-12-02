#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line of last words from a phone whose battery has hit 1%
to /output/entry.txt (1-200 characters, single line, UTF-8).

The phone has been sitting at 1% for an hour: the joke is that it was
never really dying that fast, it was just testing whether its owner
would ever put it down.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I've actually been at 1% for an hour - "
    "I just wanted to see if you'd ever put me down. "
    "You didn't. Now watch me die."
)


def last_words():
    """The phone's final line, exactly as it will be written."""
    return LINE


def write_entry(outdir):
    """Write the line to <outdir>/entry.txt without removing <outdir>.

    Stages through a temp file inside the output directory so the
    mount point itself is never touched, then swaps it in and leaves
    the result world-readable (mode 0644) for the grader.
    """
    target = Path(outdir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(".entry.txt.tmp")
    tmp.write_text(last_words(), encoding="utf-8", newline="")
    tmp.chmod(0o644)
    os.replace(tmp, target)
    target.chmod(0o644)


def resolve_outdir(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_DIR", "/output")


def main(argv):
    write_entry(resolve_outdir(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
