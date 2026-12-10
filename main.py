#!/usr/bin/env python3
"""Phone Dies at 1% — one-line joke entry.

The whole program does one small, honest job: it writes a single
funny line about a phone dying at 1% battery to /output/entry.txt.
The line was drafted from a handful of candidates (screen-dimming
panic, charger air-traffic control, market-stall bargaining) and
this one won because the turn is warm rather than mean: the phone
dies mid-text and Mum draws her own cheerful conclusion.
"""

import os

# The joke. One line, inside the 1-140 character gate.
JOKE = (
    "My phone died at 1% mid-text, right after 'I love y' to Mum "
    "— she now tells everyone her child is really into yoga."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate before writing: exactly one line, 1-140 chars.
    assert "\n" not in JOKE, "the entry must stay on one line"
    assert 1 <= len(JOKE) <= 140, f"joke is {len(JOKE)} chars, gate is 1-140"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
