"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes a single line naming Santa's backup reindeer to /output/entry.txt.
Pure standard library, no input, deterministic.
"""

import os

# The name is the joke: a backup you summon to undo the night.
LINE = (
    "Santa's backup reindeer is Ctrl+Z — the one he summons "
    "when a rooftop landing needs undoing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
