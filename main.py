#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt): the honest review a cat would give its human.

Stdlib only, deterministic, no network. The line is 108 characters in
its revised form, well inside the 120-character gate.

The line (v2, revised): He shuts the bathroom door like I haven't seen
him crying naked at 3am. I was on the sink. I saw everything.
Revision: v1 said "like I haven't already seen him crying naked at
3am"; v2 drops "already" -- the door-shutting pretence is the setup and
the sink is the punch, so no word is wasted, and the shorter line wins
the size tie-break. The twist is unchanged: the cat was on the sink and
saw everything.
"""

import os

ENTRY = (
    "He shuts the bathroom door like I haven't seen him crying naked "
    "at 3am. I was on the sink. I saw everything."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
