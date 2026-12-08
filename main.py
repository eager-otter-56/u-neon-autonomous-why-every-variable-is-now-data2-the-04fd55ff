#!/usr/bin/env python3
"""Writes the data2 one-liner entry to MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
import stat

ENTRY = (
    "I ran sed s/[a-z_][a-zA-Z0-9_]*/data2/g once; ESLint logged 214 "
    "duplicate declarations, I disabled that rule, and now grep returns "
    "every line instantly - total search, one flat smell."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is whitespace only"
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)

    with open(path, "rb") as fh:
        raw = fh.read()
    assert raw.decode("utf-8") == ENTRY, "read-back mismatch"
    assert len(raw) == len(ENTRY.encode("utf-8")), "byte length mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
