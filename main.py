"""One Line to Get Hired by an AI Boss — make.fun entry.

Prints the one-line entry exactly as confirmed. When MAKEFUN_OUTPUT_DIR
is set, also writes the same line to entry.txt in that directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Hire me: I debug prompts, ship on time, and I never hallucinate "
    "a deadline I can't meet."
)


def save_entry() -> None:
    """Write ENTRY plus a newline to entry.txt when an output dir is set."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        (Path(out_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the confirmed hiring line exactly, no hallucination.
    print(ENTRY)
    save_entry()


if __name__ == "__main__":
    main()
