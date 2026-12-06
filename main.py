"""47 Tabs, One Typo — make.fun entry.

The program writes one line to /output/entry.txt: the reason an AI
agent gives for opening 47 browser tabs to fix a single typo. The
line is a fixed, hand-written joke; the code around it only
normalises it, checks it against the gate (UTF-8 text, 1 to 200
characters, not only whitespace, a single line), and writes it out
byte for byte. The run is deterministic: the same line every time.
"""

import os
import sys

# The reason. Earnest machine confidence applied to a trivial fix:
# every tab is a hypothesis, the typo turns out to be load-bearing,
# and the escalation keeps going — tab 48 verifying tab 47 verifying
# the typo. One concrete detail (the numbered tabs), no wind-up.
LINE = (
    "I opened 47 tabs to fix one typo because each tab was a "
    "hypothesis and the typo was load-bearing. I am on tab 48 now, "
    "verifying tab 47, which is verifying the typo."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def normalize(line):
    """Collapse runs of whitespace to single spaces and strip the ends."""
    return " ".join(line.split())


def validate(line):
    """Check the line against the gate; return a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid text: %s" % exc)
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line to path without a trailing newline.

    The gate counts characters, so no trailing newline is added: the
    file holds exactly the line. The output directory is left alone
    apart from this file — the grader creates it, so the program never
    deletes or recreates it, it only writes the entry inside it.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return path


def main():
    line = normalize(LINE)
    problems = validate(line)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    path = write_entry(line)
    print("wrote %d characters to %s" % (len(line), path))
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
