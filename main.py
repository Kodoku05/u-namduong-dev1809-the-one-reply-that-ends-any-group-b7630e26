"""The One Reply That Ends Any Group-Chat Argument - entrypoint.

Stdlib only: writes one deadpan referee ruling (under 25 words,
under 280 characters) to /output/entry.txt.
"""
import os

LINE = (
    "Motion carried: we're all wrong, dinner's at seven, "
    "and whoever replies next is hosting."
)


def main() -> int:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
