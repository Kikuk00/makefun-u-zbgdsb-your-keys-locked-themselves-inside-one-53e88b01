"""One-sentence excuse spoken by a set of keys that locked itself inside."""

import os

LINE = (
    "In my defense, you keep calling the spare key under the mat "
    "'the good one,' so I clicked the latch, put the heating on, "
    "and stayed in to see how the favorite lives."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
