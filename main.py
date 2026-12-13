#!/usr/bin/env python3
"""Write the one-line excuse entry for this make.fun competition."""

import os
import stat
from pathlib import Path

LINE = (
    "In my defense, 'world' felt impersonal, so `recipients:` in my "
    "400-line config names 399 employees — at the 9:04 all-hands it said "
    "hello to everyone except Margaret, our CEO and hire #400."
)


def check_line(text: str) -> bytes:
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have padding or be only whitespace")
    return text.encode("utf-8")


def main() -> None:
    payload = check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(payload)
    target.chmod(0o644)

    written = target.read_bytes()
    if written != payload:
        raise RuntimeError("written bytes do not match the entry line")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != 0o644:
        raise RuntimeError(f"expected mode 0644, got {mode:04o}")
    print(f"wrote {target} ({len(LINE)} characters, {len(payload)} bytes)")


if __name__ == "__main__":
    main()
