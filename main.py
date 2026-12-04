"""Newspaper headline from crypto's last day (one line, <=200 chars).

The entry text lives in _headline(); main() validates the contract and
writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

_MAX_CHARS = 200


def _headline():
    # Newspaper style: subject up front, punch in the second clause.
    subject = "BITCOIN DIES"
    punch = "MILLIONS DISCOVER THEY OWNED A VERY EXPENSIVE SCREENSHOT"
    return subject + "; " + punch


def _checked_line():
    line = _headline()
    if not (1 <= len(line) <= _MAX_CHARS):
        raise ValueError("headline must be 1-200 chars, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("headline must be a single line")
    return line


def main():
    line = _checked_line()
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One trailing newline: the scorer counts 1-200 chars of text.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
