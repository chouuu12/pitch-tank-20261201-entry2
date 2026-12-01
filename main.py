#!/usr/bin/env python3
"""The Useless Invention Pitch Tank - entry 2.

Writes one line (<=200 chars) selling a completely useless everyday
invention to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. Deterministic: the pitch is a fixed string.
"""

import os

PITCH = (
    "Investors, meet the DéjàVu GPS: it only navigates to places you've "
    "already been, so you'll never get lost — you'll just never arrive "
    "anywhere new."
)


def validate(pitch: str) -> None:
    """Gate check, mirroring the bounty gate: 1-200 chars, one line,
    not only whitespace."""
    if not (1 <= len(pitch) <= 200):
        raise SystemExit(f"pitch is {len(pitch)} chars, must be 1-200")
    if "\n" in pitch or "\r" in pitch:
        raise SystemExit("pitch must be a single line")
    if not pitch.strip():
        raise SystemExit("pitch must not be only whitespace")


def main() -> None:
    validate(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(PITCH)} chars)")


if __name__ == "__main__":
    main()
