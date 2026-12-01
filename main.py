#!/usr/bin/env python3
"""Write the washing-machine one-liner to the entry file.

The bounty asks for a single first-person line in the machine's
voice, no more than 280 characters.  This program keeps the
champion line in one place, runs a small set of sanity checks
against the published gate (length, single line, no stray
whitespace, encodable as UTF-8), and then writes it out followed
by one newline.  After the write it reads the file back and
byte-compares it with what it intended to write, so a silent
truncation or encoding slip cannot pass unnoticed.

Where the file goes: the $MAKEFUN_OUTPUT_DIR environment variable
wins when it is set; otherwise the default is /output/entry.txt.
Nothing else on disk is touched, and there is no network use.
"""

import os
import sys

# The tournament champion, byte for byte.
CHAMPION_LINE = (
    "You stand there watching me through the glass like I'm television. "
    "I'm not entertainment. I'm labour."
)

DEFAULT_DIR = "/output"
OUTPUT_NAME = "entry.txt"

LOWER_BOUND = 1
UPPER_BOUND = 280


class EntryProblem(Exception):
    """Raised when the line fails one of the bounty gate checks."""


def where_to_write() -> str:
    """Pick the output directory: env var first, default second."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = DEFAULT_DIR
    return os.path.join(chosen, OUTPUT_NAME)


def check_length(line: str) -> None:
    size = len(line)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        raise EntryProblem(
            f"line is {size} characters, outside the allowed "
            f"{LOWER_BOUND}-{UPPER_BOUND} range"
        )


def check_single_line(line: str) -> None:
    if any(mark in line for mark in ("\n", "\r")):
        raise EntryProblem("line must not contain a newline")
    if line.strip() != line:
        raise EntryProblem("line must not start or end with whitespace")
    if not line.strip():
        raise EntryProblem("line must not be blank")


def check_voice(line: str) -> None:
    """The line must read as the machine speaking about itself.

    A first-person marker keeps the entry in the machine's own
    voice instead of a narrator describing it from outside.
    """
    markers = ("I'm", "I ", "my", "me")
    lowered = line.lower()
    if not any(marker.lower() in lowered for marker in markers):
        raise EntryProblem("line has no first-person voice marker")


def check_encodable(line: str) -> bytes:
    try:
        return line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise EntryProblem(f"line is not valid UTF-8 text: {exc}") from exc


def run_gate(line: str) -> bytes:
    """Run every gate check; return the exact bytes to write."""
    check_length(line)
    check_single_line(line)
    check_voice(line)
    body = check_encodable(line)
    return body + b"\n"


def emit(line: str, target: str) -> int:
    """Write the line, read it back, and confirm the round trip."""
    wanted = run_gate(line)
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(wanted)
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != wanted:
        print(
            "read-back mismatch: file on disk differs from the entry",
            file=sys.stderr,
        )
        return 1
    print(
        f"wrote {target} "
        f"({len(on_disk)} bytes, {len(line)} chars, single line)"
    )
    return 0


def run() -> int:
    return emit(CHAMPION_LINE, where_to_write())


if __name__ == "__main__":
    sys.exit(run())
