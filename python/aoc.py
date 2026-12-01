"""Shared helpers for Advent of Code 2026 solutions."""

import sys
import time
from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent.parent / "inputs"


def read_input(day: int) -> str:
    """Read inputs/dayNN.txt, or the file given as the first CLI argument."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else INPUT_DIR / f"day{day:02}.txt"
    return path.read_text(encoding="utf-8")


def run(label: str, fn, *args):
    """Run a solver part and print its answer with timing."""
    start = time.perf_counter()
    answer = fn(*args)
    print(f"{label}: {answer}  ({(time.perf_counter() - start) * 1000:.3f} ms)")
    return answer
