#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Writes a single line to /output/entry.txt: a three-word production
outage alert followed by a brief parenthetical reason, within the
140-character gate.

The joke personifies uptime as a spouse who has finally had enough:
every engineer knows the Friday deploy is the one that pages you all
weekend, so uptime filing for divorce "citing Friday deploys" lands
the whole incident history in five extra words.
"""

import argparse
import os
import sys

ENTRY = "Uptime Filed Divorce (citing Friday deploys)"

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def verify() -> int:
    """Re-run the normal write path, then validate the written entry
    against the competition's constraints. Prints PASS/FAIL per check
    and exits non-zero on any failure."""
    main()
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()

    before_paren = written.split("(", 1)[0].strip()
    checks = [
        ("single line", "\n" not in written.strip()),
        (
            f"character count within {MIN_CHARS}-{MAX_CHARS} "
            f"(got {len(written)})",
            MIN_CHARS <= len(written) <= MAX_CHARS,
        ),
        (
            f"exactly three words before the parenthesis "
            f"(got {len(before_paren.split())})",
            len(before_paren.split()) == 3,
        ),
        (
            "brief parenthetical reason present",
            written.rstrip().endswith(")") and "(" in written,
        ),
        ("written entry matches the program's entry text", written == ENTRY),
    ]

    failed = False
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        failed = failed or not ok
    print(f"entry: {written}")
    return 1 if failed else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Write the outage alert (or validate it with --verify)."
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="validate the entry against the competition's constraints",
    )
    args = parser.parse_args()
    if args.verify:
        sys.exit(verify())
    main()
