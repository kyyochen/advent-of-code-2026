# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) in Rust, C++ and Python.

Puzzle inputs are **not** committed (see `.gitignore`), per the Advent of Code author's request.

## Layout

```
inputs/            dayNN.txt puzzle inputs (gitignored)
rust/src/bin/      dayNN.rs   — Rust solutions (one binary per day)
cpp/days/          dayNN.cpp  — C++20 solutions (one executable per day)
python/days/       dayNN.py   — Python solutions
scripts/new_day.py            — creates blank templates for a day
```

## Start a new day

```powershell
py scripts/new_day.py 1           # templates only
py scripts/new_day.py 1 --fetch   # templates + download input (needs session cookie)
```

For `--fetch`, put your adventofcode.com `session` cookie in a `.aoc_session` file at
the repo root (gitignored) or in the `AOC_SESSION` environment variable.

Every solution reads `inputs/dayNN.txt` by default; pass a file path as the first
argument to use a different one (e.g. an example input).

## Run

**Rust**
```powershell
cd rust
cargo run --release --bin day01
cargo test --bin day01
```

**C++** (CMake + MSVC)
```powershell
cmake -S cpp -B cpp/build          # re-run after adding a new day
cmake --build cpp/build --config Release --target day01
.\cpp\build\Release\day01.exe
```

**Python**
```powershell
.\.venv\Scripts\python python\days\day01.py
```

## Setup

- Rust via [rustup](https://rustup.rs) (stable, MSVC target)
- Visual Studio 2022 Build Tools (C++ workload) + CMake
- Python 3.14 — `py -m venv .venv` then `.\.venv\Scripts\pip install -r python\requirements.txt`
