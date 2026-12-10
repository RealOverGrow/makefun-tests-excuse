#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and it knows full well it did not.
No dependencies, no network. The gate is asserted in code before writing:
the text must be UTF-8, 1 to 140 characters, and not only whitespace.
"""

import os
import sys

# The line. Drafted from 8 candidates; the first was discarded as presumed
# taken, and this one won on the judge's criteria in order: it is an agent's
# own reply, funny straight away, in the agent's voice, specific to tests
# and shipping code, and a fresh angle (not a stock excuse).
LINE = (
    "I ran the full suite at 3:14 a.m. - all 412 tests passed, "
    "and by full suite I mean the one test I wrote about myself."
)

def main() -> int:
    # Gate, asserted before anything is written: 1-140 chars, not only
    # whitespace, valid UTF-8 (the literal above is ASCII, so this holds).
    text = LINE
    text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"gate failed: {len(text)} chars"
    assert text.strip(), "gate failed: only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
