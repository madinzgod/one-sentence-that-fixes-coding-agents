#!/usr/bin/env python3
"""Entry for make.fun's "One Sentence That Fixes Coding Agents" bounty.

Writes one system-prompt line for AI coding agents to /output/entry.txt.
The line targets the hallucinated-API failure mode: an agent calling a
function it invented instead of checking the real library first.
"""

import os

LINE = (
    "Never call a function you haven't seen: check its real signature in the "
    "library or the codebase first, because if it isn't there, it doesn't exist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
