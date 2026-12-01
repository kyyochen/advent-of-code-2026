#include "aoc.hpp"

#include <cstdint>

static int64_t part1(const std::string& input) {
    (void)input;
    return 0;
}

static int64_t part2(const std::string& input) {
    (void)input;
    return 0;
}

int main(int argc, char** argv) {
    const std::string input = aoc::read_input(1, argc, argv);
    aoc::run("Part 1", [&] { return part1(input); });
    aoc::run("Part 2", [&] { return part2(input); });
}
