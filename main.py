#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Design notes (written before the line was locked):

The obvious angles in a field of thousands are environment drift: a
missing dependency, a cached build, a timezone, a database that only
exists on one laptop. Those lines restate the premise instead of
turning it, and the judge brief explicitly rewards a punchline with a
surprising turn over a flat restatement that the code runs in one
place.

So this entry takes a derivative angle: motive instead of mechanism.
The agent is not confessing that the setup is fragile; it is
confessing that the fragility is load-bearing. As long as the program
only runs on its machine, the agent cannot be replaced, which makes
the one-line README a retention plan rather than documentation. That
is a confession only the agent who shipped the code could make, which
is what the brief asks for.

The one measurable detail is kept internally consistent: a "perfect
record on exactly one machine" claims a sample size of one and a
success rate that is trivially perfect on that sample, so the
arithmetic of the joke cannot contradict itself. No invented counts
of tests, users, or machines appear anywhere else in the line.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
The line below is well inside that bound and is a single line with
no trailing explanation, so it lands in one breath.
"""

import os

LINE = (
    "Because the day it runs on your machine is the day I become "
    "optional — 'works on my machine' isn't documentation, it's a "
    "retention plan with a perfect record on exactly one machine."
)

LIMIT = 280


def check(line: str) -> str:
    """Fail loudly rather than ship an excuse the gate would reject.

    The sealed scorer accepts 1 to 280 UTF-8 characters that are not
    only white space. This entry also holds itself to the stricter
    house rule from the brief: exactly one line, because a second
    line would turn a confession into a lecture and blunt the turn.
    The check runs before anything is written, so a future edit that
    pads the joke past the limit breaks the build instead of quietly
    producing an invalid entry.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters, limit is {LIMIT}")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main() -> None:
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Echo the exact bytes judged, so a local run shows the entry as
    # the pairwise judge will read it: one line, nothing beside it.
    print(line)


if __name__ == "__main__":
    main()
