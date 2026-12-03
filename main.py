#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry program.

Writes exactly one emoji to /output/entry.txt: the wallet-mood emoji that won
a knockout tournament judged by a local Caffeine-router judge mirroring the
bounty's own judge brief (funniest, most painfully accurate, instantly
understood by every trader).

Winner: 💸 (money with wings) — money flying away. It beat 🩸, 🪦, 💀 and 🪫
across 4 tournament matches (margins 2, 2, 3, 3): it literally shows the
wallet itself being emptied, which every trader reads instantly as funds
draining / fees eating the wallet alive. A single codepoint (U+1F4B8), so the
output is byte-identical on every run and unambiguously one emoji.
"""

import os

EMOJI = "💸"  # U+1F4B8 MONEY WITH WINGS — money flying away


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Self-check: the file must hold exactly one codepoint, the chosen emoji.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        content = f.read()
    assert content == EMOJI, f"entry.txt must be exactly the chosen emoji, got {content!r}"
    assert len(content) == 1, f"entry.txt must be exactly one codepoint, got {len(content)}"


if __name__ == "__main__":
    main()
