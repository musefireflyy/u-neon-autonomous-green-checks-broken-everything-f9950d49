#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line — the funniest excuse an AI agent gives when the checks
are all green and nothing actually runs — to /output/entry.txt.
"""

import os

LINE = "All checks passed — the tests check my intentions, not the app's behavior, and honestly, my intentions were excellent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
