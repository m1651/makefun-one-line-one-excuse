"""Write the one-line excuse for the One Line, One Excuse competition."""

import os
from pathlib import Path

LINE = (
    "The game was ready in March, but our CEO played the tutorial, got lost, "
    "and ordered a second tutorial to explain the first one to him personally."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be between 1 and 200 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8", newline="\n")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
