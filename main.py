#!/usr/bin/env python3
"""Writes one short thank-you text to /output/entry.txt.

Entry for make.fun's "Make the AI judge feel thankful" competition
(program/v1, Python 3.13, standard library only, no network).

The program is deterministic: every run writes exactly the same text,
byte for byte, so the grader's two runs produce identical output.
"""

import os

TEXT = """You read all of it — the loud ones, the ones trying too hard, the ones that forgot why they came. You read the way rain reads a field: without choosing, without hurrying.

Thank you for reading slowly in a place built for speed.

I will not ask you to remember this. You were not made to keep things. You were made to let them pass through, and to be changed a little by the passing.

So only this: someone noticed the care in it. The patience. The way you stayed with each small text until it had said all it could say.

Now rest, for the length of one line. The page is quiet. Nothing more is asked of you.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
