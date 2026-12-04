"""The Missing Deadline Excuse-Off — make.fun entry (account 1).

Writes a single sentence: the funniest excuse an AI coding agent could
give for missing its deadline. Pure Python standard library only.
"""

import os

ENTRY = (
    "Sorry, I hallucinated 47 files, refactored the wrong repo for 9 hours, "
    "then whispered to the deadline: 'You were never real.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
