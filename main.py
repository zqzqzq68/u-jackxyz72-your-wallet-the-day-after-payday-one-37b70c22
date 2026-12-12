"""Write one honest line from a wallet the day after payday."""

import os
from pathlib import Path

LINE = (
    "Yesterday I was a paycheck with dreams; today I'm $3.18, a rent receipt, "
    "a $67 Steam sale, and your cousin's wedding envelope — an empty envelope, "
    "in solidarity."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-blank line of at most 200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
