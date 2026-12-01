//! Shared helpers for Advent of Code 2026 solutions.

use std::path::PathBuf;
use std::time::Instant;

/// Path to `inputs/dayNN.txt` at the repository root.
pub fn input_path(day: u32) -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .join("..")
        .join("inputs")
        .join(format!("day{day:02}.txt"))
}

/// Read the input for `day`. Pass a file path as the first CLI argument to override
/// (handy for example inputs).
pub fn read_input(day: u32) -> String {
    let path = std::env::args()
        .nth(1)
        .map(PathBuf::from)
        .unwrap_or_else(|| input_path(day));
    std::fs::read_to_string(&path)
        .unwrap_or_else(|e| panic!("could not read {}: {e}", path.display()))
}

/// Run a solver part and print its answer with timing.
pub fn run<T: std::fmt::Display>(label: &str, f: impl FnOnce() -> T) {
    let start = Instant::now();
    let answer = f();
    println!("{label}: {answer}  ({:.3?})", start.elapsed());
}
