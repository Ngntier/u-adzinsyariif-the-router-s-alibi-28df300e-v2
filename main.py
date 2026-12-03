"""The Router's Alibi — a one-line excuse from a WiFi router.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic: the same line every run.
"""

import os
from pathlib import Path

LINE = (
    "Sorry \u2014 I heard the interviewer ask your salary expectations "
    "and panicked on your behalf."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
