#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one BTC price call for tomorrow (9 Dec 2026) to entry.txt.

The call is a single committed thesis: direction, price target, one
named catalyst inside the next 24 hours, and an exact invalidation
level. Standard library only, no network access, deterministic output.

Anchors (CoinGecko, checked live 8 Dec 2026 ~07:21 WIB): BTC $47,419,
24h high $48,702, 24h low $45,875, 7d -20.37%. Weekend crash low
~$40,800, Monday rebound high ~$48,700.

The program takes no input files: MAKEFUN_INPUT_DIR (and /input) is
accepted and ignored, while the output honours MAKEFUN_OUTPUT_DIR
(else /output, else ./output).
"""

import os
import re

CALL = (
    "BTC runs to $50,000 tomorrow: a daily close above the $48,700 "
    "Monday high forces the shorts that sold the weekend crash to "
    "cover, and the same fear that dumped it to the weekend low now "
    "chases it higher \u2014 dead on a close back below $46,000."
)


def output_dir():
    """Resolve the output directory.

    Honors MAKEFUN_OUTPUT_DIR, else /output, else ./output.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def sentence_count(text):
    """Count sentence terminators, ignoring periods inside numbers."""
    scrubbed = re.sub(r"\d\.\d", "0", text)
    return scrubbed.count(".") + scrubbed.count("!") + scrubbed.count("?")


def main():
    text = CALL
    if not (1 <= len(text) <= 400):
        raise SystemExit("call must be 1-400 characters, got %d" % len(text))
    if sentence_count(text) > 2:
        raise SystemExit("call must be 1-2 sentences")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
