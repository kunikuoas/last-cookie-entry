"""Write the last-cookie excuse to /output/entry.txt."""

import os

LINE = (
    "The last cookie looked lonely, so I adopted it into my stomach, "
    "where it now has plenty of company."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
