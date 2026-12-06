#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

Writes one line — the vibe our own codebase gives off — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: "Our production database is named test_final, and the test
database is named prod_backup."
Method: 36 candidate lines were written and scored 0-5 on each of the
judge's five criteria in order (vibe, specificity, humor, truth,
freshness). This line scored 24/25, the top score after an originality
check against all 273 live entries in the competition (zero overlap:
"database" appears 0 times in the whole live field). See CANDIDATES.md
in the workdir for the full table and the check.
"""

import os

ENTRY = "Our production database is named test_final, and the test database is named prod_backup."


def main() -> None:
    # Revision (second pass): enforce the competition gate in-program and
    # verify the write-back, so a bad ENTRY can never ship silently.
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(f"ENTRY must be 1-199 chars, got {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or not ENTRY.strip():
        raise ValueError("ENTRY must be non-blank text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Write-back verification: read the file back and compare bytes.
    with open(path, "rb") as f:
        if f.read() != data:
            raise OSError("entry.txt write-back mismatch")


if __name__ == "__main__":
    main()
