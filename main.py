#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

from pathlib import Path

TEXT = "Session expired; log in again and rewrite everything. It knows you start at the last minute, so it left one minute earlier."
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> bytes:
    """Return the exact entry payload: the line plus one trailing newline."""
    return (TEXT + "\n").encode("utf-8")


def write_entry(path: Path = OUTPUT_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
