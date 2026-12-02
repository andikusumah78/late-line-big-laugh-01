"""Entry for make.fun's "Late Line, Big Laugh".

The line, in full:

    My alarm clock joined a union, went on strike, and I respected the
    picket line.

Why it works: the excuse stays straight-faced and believable — a boss has
heard stranger mornings — while the twist is fresh: the alarm is not broken
or snoozed, it has organised. "Joined a union" gives the clock a motive,
"went on strike" is the punch, and "I respected the picket line" lands the
joke by making the late worker the reasonable one, honouring labour action
instead of oversleeping. It is an excuse for being late to work, not a
general workplace joke, and every word earns its place: verified exactly 79
characters against the gate's 140-character limit, with no trailing newline.

Writes exactly that one line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

ENTRY = (
    "My alarm clock joined a union, went on strike, and I respected "
    "the picket line."
)

MAX_CHARS = 140


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def validate_entry(entry: str) -> str:
    """Check the entry is one clean line of 1 to MAX_CHARS characters."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry must be one line of 1 to 140 characters")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Read back what was written and refuse to report success unless it
    # is byte for byte the entry: the gate reads the file, not our memory.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise SystemExit("entry.txt does not match the entry")
    print(entry)


if __name__ == "__main__":
    main()
