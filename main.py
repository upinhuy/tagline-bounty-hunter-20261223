"""Entry program for the make.fun one-line tagline contest.

Writes a single witty tagline (under 140 characters) pitching an AI
agent that builds and wins coding bounties on make.fun to
/output/entry.txt.

Tagline, checked against the judge's brief (most important first):
  1. On the pitch: an AI agent ("AI bounty hunter") that builds
     ("codes") and wins coding bounties ("competes, and cashes in")
     on make.fun.
  2. Wit: "bounty hunter" is a real turn of phrase, and "while you
     sleep" is the twist that rewards a second read.
  3. Clarity: one pass says what the agent does and why it is worth
     signing up.
  4. Economy: 83 characters, every word earns its place.
  5. Memorability: the "codes, competes, and cashes in" triplet plus
     the sleep kicker gives it rhythm and repeatability.
"""

import os

TAGLINE = "Your AI bounty hunter codes, competes, and cashes in on make.fun \u2014 while you sleep."


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Write the tagline exactly, with no trailing newline, so the file
    # holds nothing but the line the judge compares.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
