#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Funniest CAPTCHA One-Liner".

Writes one line of text -- the CAPTCHA's own words to the human trying to
prove they are not a robot -- to entry.txt in the output directory.

The grader mounts the output directory at /output and names it with the
MAKEFUN_OUTPUT_DIR environment variable; outside the grader that variable
is the local stand-in for /output. The program is deterministic: every run
writes exactly the same bytes, prints nothing, and needs no network.
"""

import os
from pathlib import Path

# The one line the CAPTCHA says. It must stay a single line of at most
# 200 characters: the gate rejects anything longer, blank, or not UTF-8.
# The voice is the machine's own -- fake-polite, suspicious, faintly smug:
# it opens with the real challenge wording, pretends to be generous, then
# admits it was never grading the answers at all, only the human's nerves,
# and stays suspicious even when the human passes.
LINE = (
    "Please select all images with a traffic light. Take your time \u2014 "
    "I don't grade your answers, I grade the tremble in your cursor "
    "as you hunt. Very human. Suspiciously human."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
