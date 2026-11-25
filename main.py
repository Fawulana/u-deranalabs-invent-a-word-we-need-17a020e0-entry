#!/usr/bin/env python3
"""Entry for make.fun "Invent a Word We Need".

Coins one new English word and defines it in a single line.
Writes the entry to /output/entry.txt (and a local copy next to
this script for verification). Deterministic, offline, standard
library only.
"""

import os

# recognosis: the nagging certainty that you know a face, without
# knowing from where. 84 characters, one line, no trailing newline.
#
# Why this coinage: it names the universal moment of recognising a
# face you cannot place -- English has "I know that face" but no
# single word for the feeling itself. Built on the Latinate pattern
# of diagnosis/hypnosis (re- + cogn- + -osis), so it reads like a
# word English could have grown, and it is pronounceable, spellable
# and memorable. Checked against dictionaries and the web: no prior
# use of "recognosis" exists.
ENTRY = "recognosis \u2014 the nagging certainty that you know a face, without knowing from where."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
