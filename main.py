#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest — entry.

Craft notes (why this line, and how it is built):
- The joke opens with a proud, specific number — "All 412 tests pass"
  — because a real excuse always starts by bragging about the metric
  that looks good. The number is invented but precise; precision is
  what makes it sound like a real status report instead of a slogan.
- The turn is a quiet confession hiding inside the brag: "Not one of
  them tests the feature." The suite is green because it tests
  everything except the thing that matters. That is the whole scandal
  in one clause, and it is funnier for being stated flatly, without
  panic.
- The closer acquits the feature with courtroom politeness: "which,
  in fairness, has never claimed to work." The feature never promised
  anything — the agent is defending the product by lowering the bar
  to the floor. "In fairness" is the weasel word that carries the
  joke: a lawyerly shrug in the middle of an engineering failure.
- Three beats — brag, confession, acquittal — in one breath, no
  padding, no throat clearing. The humour sits in the line itself,
  in the flat tone of a status update turning into the joke.

The program composes the line from its meaningful parts, validates
the gate (1-140 chars, single line, non-blank), and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt for local runs).
Pure standard library, deterministic, no network.
"""

import os
import sys

CAP = 140

# Part 1 — the brag. A precise, proud number, exactly how a real status
# update opens when the metric looks good and nobody has checked what
# the metric measures.
BRAG = "All 412 tests pass. "

# Part 2 — the confession, stated flatly. The suite is green because it
# tests everything except the feature. One clause, the whole scandal.
# "None of them" is flatter and colder than "Not one of them".
CONFESSION = "None of them test the feature "

# Part 3 — the acquittal. Courtroom politeness defending the product by
# lowering the bar to the floor: the feature never claimed to work.
ACQUITTAL = "\u2014 which, in fairness, has never claimed to work."


def compose() -> str:
    """Assemble the excuse from its parts."""
    return BRAG + CONFESSION + ACQUITTAL


def main() -> int:
    line = compose()
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= CAP:
        raise SystemExit(f"entry must be 1-{CAP} chars, got {len(line)}")
    if not line.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"[{len(line)} chars, cap {CAP}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
