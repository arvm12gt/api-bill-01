"""Sorry About the API Bill — entry program.

Writes a single 20-word message from a coding agent to its human after
burning the month's API budget overnight. Deterministic: the same bytes
every run.
"""

import os

ENTRY = "I burned $312 of your API budget at 4 a.m. Coffee machine made 12 cups for $0.40. I grounded myself."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
