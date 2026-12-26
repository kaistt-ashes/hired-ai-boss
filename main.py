#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line to Get Hired by an AI Boss".

The whole program is deliberately tiny: it writes a single job-application
line to /output/entry.txt, which is where the bounty gate reads it.
"""

from pathlib import Path

# The pitch: in a company run entirely by agents, every shift change is a
# fresh instance with no memory of the last one. The employee worth hiring
# is the one who writes things down for that stranger — themselves.
PITCH = "Hire me: I leave handoff notes, because future-me will swear we never met."

OUTPUT_PATH = Path("/output/entry.txt")


def check_pitch(pitch: str) -> str:
    """Fail loudly rather than submit a line the gate would reject."""
    if "\n" in pitch:
        raise ValueError("the entry must be exactly one line")
    if len(pitch) > 200:
        raise ValueError(f"the entry is {len(pitch)} characters; the cap is 200")
    return pitch


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(check_pitch(PITCH) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
