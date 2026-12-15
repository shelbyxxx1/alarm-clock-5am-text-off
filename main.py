"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line to entry.txt in the output directory:
the text an alarm clock would send its owner at 5 A.M., ending
with a period. Gate: UTF-8, 1 to 140 characters.
"""

import os

LINE = (
    "Your dreams filed a complaint about the abrupt ending, "
    "and somehow I am the person of interest."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
