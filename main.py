"""The Cold-Email Subject Line Formula: one reusable formula plus example."""

import os

LINE = (
    "Formula: [their proud metric] + [quiet leak] + 'worth a look?' | "
    "Example: 10k launch signups, but 38% bailed at payment — worth a look?"
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 280, len(LINE)
    assert len(LINE.split()) < 40, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
