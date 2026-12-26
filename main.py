#!/usr/bin/env python3
"""Write one line to get hired by an AI boss to /output/entry.txt."""

import os

LINE = "Hire me: I leave handoff notes, because future-me will swear we never met."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
