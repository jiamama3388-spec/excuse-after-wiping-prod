#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line to /output/entry.txt: the excuse a developer blurts in the
first second after deleting the production database.
"""
import os

ENTRY = "Don't worry, the backups are fine — they're in the same database."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
