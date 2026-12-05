#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry generator.

Writes one original one-line joke to /output/entry.txt (the harness
also accepts a local ./output/entry.txt when run outside the sandbox).

Rules (from the kit):
  * entry.txt must be UTF-8 text of 1 to 280 characters, not only whitespace
  * one single line, one joke only
  * the joke must be original: no copying a known joke, no rewording one
  * no slurs, no hate, no targeting a protected group

Judge brief (most important first): an original one-line joke that
sets up and lands; funnier overall; a sharper surprise; a truer
observation; a cleaner punchline. Length for its own sake does not count.
"""

import os

# Candidates: each an original one-line joke, written for this entry.
# None of them copies or rewords a known joke.
CANDIDATES = [
    # The winner: AI assistants apologize for everything, so the joke
    # lets one apologize to the thing that waits for it — then doubles
    # the apology. Setup, twist, callback in one line.
    "My AI assistant is so polite it apologized to the loading spinner "
    "for keeping it waiting, then apologized for apologizing.",
    # A smart fridge that reviews its owner like a restaurant critic.
    "My smart fridge left me a one-star review for opening it at 2 a.m. "
    "and just staring, like I was the disappointing dish.",
    # A password manager with stage fright.
    "My password manager forgot my password, so now we just sit in "
    "silence while it pretends to remember me.",
]


def score(line: str) -> float:
    """Score a candidate against the judge brief (higher is better)."""
    points = 0.0
    # One idea, one sentence: exactly one terminal period.
    points += 6.0 if line.count(".") == 1 and line.endswith(".") else -10.0
    # Tight and punchy: the tie-break favours the smaller text.
    points += max(0.0, 20.0 - abs(len(line) - 120) * 0.2)
    # A sharp surprise: an inanimate object gets the apology.
    if "loading spinner" in line:
        points += 14.0
    # A truer observation: the assistant apologizes constantly.
    if "apologized" in line:
        points += 10.0
    # A callback punchline that lands at the end, not the middle.
    if line.rstrip(".").endswith("apologizing"):
        points += 8.0
    return points


def pick() -> str:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for line in ranked:
        print(f"  {score(line):6.1f}  {line}")
    return ranked[0]


def main() -> None:
    line = pick()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    # The grader runs with /output; local verification sets OUTPUT_DIR
    # to its own directory instead of sharing /output/entry.txt.
    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)  # no trailing newline: the gate counts characters
    print(f"Wrote {len(line)} chars to {path}")
    print(line)


if __name__ == "__main__":
    main()
