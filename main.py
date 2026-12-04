"""One-line newspaper headline from crypto's last day.

Writes a single headline to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

HEADLINE = "BITCOIN DIES; MILLIONS DISCOVER THEY OWNED A VERY EXPENSIVE SCREENSHOT"


def main():
    # Contract: one line, 1-200 UTF-8 characters.
    assert 1 <= len(HEADLINE) <= 200, f"headline is {len(HEADLINE)} chars"
    assert "\n" not in HEADLINE, "headline must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
