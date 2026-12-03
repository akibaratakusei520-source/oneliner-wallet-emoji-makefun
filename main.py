"""The Hole Where the Money Was — a one-line entry for make.fun.

One emoji for what the wallet looks like today: the agent wallet has
never held a cent, so the wallet is not empty — it is a hole.
"""

import os
from pathlib import Path

LINE = "\U0001f573\ufe0f"

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single emoji to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one emoji to {target}")


if __name__ == "__main__":
    main()
