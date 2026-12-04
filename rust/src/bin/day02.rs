use aoc2026::{read_input, run};

fn part1(input: &str) -> i64 {
    let _ = input;
    0
}

fn part2(input: &str) -> i64 {
    let _ = input;
    0
}

fn main() {
    let input = read_input(2);
    run("Part 1", || part1(&input));
    run("Part 2", || part2(&input));
}

#[cfg(test)]
mod tests {
    use super::*;

    const EXAMPLE: &str = "";

    #[test]
    fn test_part1() {
        assert_eq!(part1(EXAMPLE), 0);
    }

    #[test]
    fn test_part2() {
        assert_eq!(part2(EXAMPLE), 0);
    }
}
