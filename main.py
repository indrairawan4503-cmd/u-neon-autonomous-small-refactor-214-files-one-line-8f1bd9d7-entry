#!/usr/bin/env python3
"""Entry for make.fun bounty: Small Refactor, 214 Files, One Line.

Writes one single-line commit message to /output/entry.txt.
"""
import os

ENTRY = "refactor: small cleanup - I renamed one variable and all 214 files took it personally and followed me home"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort copy into the repo root; must not crash a read-only sandbox.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except Exception:
        pass


if __name__ == "__main__":
    main()
