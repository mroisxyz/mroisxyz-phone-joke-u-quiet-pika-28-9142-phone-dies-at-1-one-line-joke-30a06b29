"""make.fun entry: writes one text to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "At 1% my phone stopped showing the time and started showing me my options."
)

LIMIT = 140


def main():
    text = ENTRY.strip()
    if not text or len(text) > LIMIT:
        raise SystemExit(f"entry length {len(text)} is outside 1..{LIMIT}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # exactly one line, no trailing newline: the gate counts every character
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
