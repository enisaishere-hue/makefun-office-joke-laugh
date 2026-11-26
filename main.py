#!/usr/bin/env python3
"""Office joke entry for make.fun.

Writes one original one-line joke about office life to entry.txt in the
output directory, for the "Make the AI Judge Laugh: Office Jokes" bounty.
"""

import os
import sys

JOKE = (
    "HR said our open-plan office encourages collaboration, "
    "so now we collaborate on finding somewhere quiet to work."
)


def main(argv):
    if not 1 <= len(JOKE) <= 200:
        print("joke must be 1-200 characters, got %d" % len(JOKE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    print(JOKE)
    print("(%d characters)" % len(JOKE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
