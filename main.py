#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

The contest asks for a single sentence that gives an excuse for why
a game studio has delayed its biggest game yet again. Each entry is
one line of text, at most 200 characters, and nothing else: no setup,
no lists, no multiparagraph bits. The sealed scorer only accepts 1
to 200 characters, so the assert below enforces that cap before any
file is written.

The excuse is funny because it is specific and almost believable:
the final boss looks exactly like the lead artist's landlord, and
legal will not let the studio ship a boss the team is personally
afraid of. One sentence, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the final boss looks like the lead artist's landlord.
# 179 characters: the excuse works because it is almost believable —
# a legal problem, not a technical one, is why the game slips again.
ENTRY = "We delayed the game again because our lead artist discovered the final boss looks exactly like his landlord, and legal says we cannot ship a boss the team is personally afraid of."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
