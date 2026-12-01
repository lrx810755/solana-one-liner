"""make.fun entry: The Solana One-Liner Open.

Writes the one-line pitch for Solana to entry.txt.
"""

import os
from pathlib import Path

# One line pitching Solana to someone who has never used the network.
# One line, 126 characters, within the 1-200 character limit.
# Entry is 126 chars of a 200-char limit; entry.txt has no trailing newline.
WORD = "Solana settles a payment before your card reader finishes thinking; the internet's cash register, open to anyone with a phone."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
