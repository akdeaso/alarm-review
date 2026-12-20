#!/usr/bin/env python3
"""Emit the one-line alarm clock review for the make.fun bounty.

The program keeps the review in a single constant, checks that it obeys
the contest constraints, and writes it atomically to entry.txt inside
the directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
import sys
import tempfile
from pathlib import Path

REVIEW = (
    "Five stars. It shrieks at 6:30, I slap snooze at 6:30:04. "
    "Four seconds is our whole conversation, daily, for six years."
)

MIN_LENGTH = 1
MAX_LENGTH = 140


def first_bad_character(text):
    """Describe the first character that is not printable ASCII, if any.

    Printable ASCII here means codes 32 through 126 inclusive, which
    automatically excludes newline, carriage return, tab, every other
    control character, DEL, and anything outside the ASCII range.
    """
    for char in text:
        code = ord(char)
        if 32 <= code <= 126:
            continue
        if code < 32 or code == 127:
            return f"control character U+{code:04X} not allowed"
        return f"non printable-ASCII character {char!r} not allowed"
    return None


def validate(text):
    """Return a list of problems found in the candidate line.

    The checks mirror the bounty rules one by one: the line must exist,
    fit the length window, stay on a single line, use printable ASCII
    only, and keep its spacing clean with no doubled or edge spaces.
    """
    problems = []

    if not text:
        problems.append("entry must not be empty")
        return problems

    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        problems.append(
            f"entry length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    bad_character = first_bad_character(text)
    if bad_character is not None:
        problems.append(bad_character)

    if text != text.strip():
        problems.append("entry must not start or end with a space")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    return problems


def output_directory():
    """Resolve where entry.txt belongs."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_atomically(directory, text):
    """Write text plus a trailing newline via a temp file and rename."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    handle, temp_name = tempfile.mkstemp(
        dir=str(directory), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(handle, "w", encoding="ascii", newline="\n") as stream:
            stream.write(text)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temp_name, 0o644)
        os.replace(temp_name, target)
    except BaseException:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise
    return target


def main():
    problems = validate(REVIEW)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    destination = write_atomically(output_directory(), REVIEW)
    print(f"wrote {len(REVIEW)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
