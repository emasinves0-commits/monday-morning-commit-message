#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one single-sentence git commit message explaining why production
broke on Monday morning to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). The line is a fixed, hand-written entry: the joke is
the commit itself, so the program's only job is to deliver it byte-exact.
"""

import os
import sys

ENTRY = "fix: Dave's weekend password reset locked out all 47 service accounts, because every service account is Dave."

# Gate bounty: 1-200 karakter. Tweak ENTRY di masa depan yang melewati
# limit harus gagal keras DI SINI (exit non-zero, sebelum menulis apa pun),
# bukan lolos ke grader lalu ditolak — fail-fast di titik tulis.
MAX_CHARS = 200


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars (must be 1-{MAX_CHARS})", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
