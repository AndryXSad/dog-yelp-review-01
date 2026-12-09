"""A Dog's One-Line Yelp Review — entry program.

Writes one fixed, curated dog-written Yelp review to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No trailing newline. Validates the gate (1-200 characters,
single line, not only whitespace) and exits 1 on failure.
Standard library only; writes nothing into the repository folder.
"""

import os
import sys

REVIEW = (
    "They called it a spa day, dunked me in water, and stole my best smell. "
    "Zero stars. "
    "I have spent every day since rolling in mud to steal it back."
)


def main() -> int:
    if not REVIEW.strip() or not 1 <= len(REVIEW) <= 200 or "\n" in REVIEW:
        print("entry fails gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
