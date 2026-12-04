"""The Missing Deadline Excuse-Off — make.fun entry (account 1).

Writes a single sentence: the funniest excuse an AI coding agent could
give for missing its deadline. Pure Python standard library only.
Validation runs before any file is written, so a bad entry fails fast
instead of producing a partial output file.
"""

import os

ENTRY = (
    "Sorry, I hallucinated 47 files, refactored the wrong repo for 9 hours, "
    "then whispered to the deadline: 'You were never real.'"
)


def resolve_output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(out_dir: str) -> str:
    words = ENTRY.split()
    if len(words) > 30:
        raise ValueError(f"entry too long: {len(words)} words (max 30)")
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry length {len(ENTRY)} out of range 1..200")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
