"""Command-line input and output for the Tetris grid engine."""

import sys

from .engine import PiecePlacement, height_after_dropping


def _parse_line(line: str) -> list[PiecePlacement]:
    return [(entry[0], int(entry[1:])) for entry in line.strip().split(",")]


def main() -> int:
    for line in sys.stdin:
        placements = _parse_line(line)
        sys.stdout.write(f"{height_after_dropping(placements)}\n")
    return 0
