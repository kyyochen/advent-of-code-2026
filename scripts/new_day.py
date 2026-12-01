"""Create blank solution templates for a day in Rust, C++ and Python.

Usage:
    py scripts/new_day.py 1            # create templates for day 01
    py scripts/new_day.py 1 --fetch    # ...and download your input

--fetch reads your adventofcode.com session cookie from the AOC_SESSION
environment variable or from a `.aoc_session` file at the repo root (gitignored).
Inputs are saved to inputs/dayNN.txt, which is gitignored.
"""

import argparse
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = 2026

RUST = """use aoc2026::{{read_input, run}};

fn part1(input: &str) -> i64 {{
    let _ = input;
    0
}}

fn part2(input: &str) -> i64 {{
    let _ = input;
    0
}}

fn main() {{
    let input = read_input({day});
    run("Part 1", || part1(&input));
    run("Part 2", || part2(&input));
}}

#[cfg(test)]
mod tests {{
    use super::*;

    const EXAMPLE: &str = "";

    #[test]
    fn test_part1() {{
        assert_eq!(part1(EXAMPLE), 0);
    }}

    #[test]
    fn test_part2() {{
        assert_eq!(part2(EXAMPLE), 0);
    }}
}}
"""

CPP = """#include "aoc.hpp"

#include <cstdint>

static int64_t part1(const std::string& input) {{
    (void)input;
    return 0;
}}

static int64_t part2(const std::string& input) {{
    (void)input;
    return 0;
}}

int main(int argc, char** argv) {{
    const std::string input = aoc::read_input({day}, argc, argv);
    aoc::run("Part 1", [&] {{ return part1(input); }});
    aoc::run("Part 2", [&] {{ return part2(input); }});
}}
"""

PYTHON = """import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import read_input, run  # noqa: E402


def part1(data: str):
    return 0


def part2(data: str):
    return 0


if __name__ == "__main__":
    data = read_input({day})
    run("Part 1", part1, data)
    run("Part 2", part2, data)
"""


def write(path: Path, content: str) -> None:
    if path.exists():
        print(f"  skip   {path.relative_to(ROOT)} (exists)")
        return
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"  create {path.relative_to(ROOT)}")


def fetch_input(day: int) -> None:
    dest = ROOT / "inputs" / f"day{day:02}.txt"
    if dest.exists():
        print(f"  skip   {dest.relative_to(ROOT)} (exists)")
        return
    session = os.environ.get("AOC_SESSION")
    session_file = ROOT / ".aoc_session"
    if not session and session_file.exists():
        session = session_file.read_text().strip()
    if not session:
        sys.exit("No session cookie: set AOC_SESSION or create .aoc_session")
    req = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={
            "Cookie": f"session={session}",
            "User-Agent": os.environ.get(
                "AOC_USER_AGENT", "personal advent-of-code input fetcher (scripts/new_day.py)"
            ),
        },
    )
    with urllib.request.urlopen(req) as resp:
        dest.write_bytes(resp.read())
    print(f"  create {dest.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("day", type=int)
    parser.add_argument("--fetch", action="store_true", help="download your puzzle input")
    args = parser.parse_args()
    if not 1 <= args.day <= 25:
        sys.exit("day must be between 1 and 25")

    d = args.day
    write(ROOT / "rust" / "src" / "bin" / f"day{d:02}.rs", RUST.format(day=d))
    write(ROOT / "cpp" / "days" / f"day{d:02}.cpp", CPP.format(day=d))
    write(ROOT / "python" / "days" / f"day{d:02}.py", PYTHON.format(day=d))
    if args.fetch:
        fetch_input(d)


if __name__ == "__main__":
    main()
