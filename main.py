#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

Writes one original fortune-cookie line for a software developer to
/output/entry.txt. The line is kept as a single literal so the program's
output is exactly the fortune, nothing more.
"""

from pathlib import Path

# The fortune in its three beats: the promise, the calm, the twist.
# Kept as separate clauses so the rhythm stays visible in the code.
_CLAUSES = (
    "One day the tests will be green",
    "the build will be quiet",
    "and you will distrust the silence.",
)

FORTUNE = ", ".join(_CLAUSES[:2]) + ", " + _CLAUSES[2]

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def main() -> None:
    fortune = FORTUNE.strip()
    if not fortune:
        raise SystemExit("fortune is empty")
    if len(fortune) > MAX_CHARS:
        raise SystemExit(
            f"fortune is {len(fortune)} characters, over the {MAX_CHARS} limit"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(fortune, encoding="utf-8")
    print(f"Wrote {len(fortune)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
