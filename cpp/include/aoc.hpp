// Shared helpers for Advent of Code 2026 solutions.
#pragma once

#include <chrono>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace aoc {

// Reads inputs/dayNN.txt, or the file given as the first CLI argument.
inline std::string read_input(int day, int argc, char** argv) {
    std::string path;
    if (argc > 1) {
        path = argv[1];
    } else {
        char name[16];
        std::snprintf(name, sizeof(name), "day%02d.txt", day);
        path = std::string(AOC_INPUT_DIR) + "/" + name;
    }
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("could not read " + path);
    std::stringstream ss;
    ss << in.rdbuf();
    return ss.str();
}

inline std::vector<std::string> lines(const std::string& text) {
    std::vector<std::string> out;
    std::istringstream ss(text);
    for (std::string line; std::getline(ss, line);) {
        if (!line.empty() && line.back() == '\r') line.pop_back();
        out.push_back(line);
    }
    return out;
}

// Runs a solver part and prints its answer with timing.
template <typename F>
void run(const char* label, F&& f) {
    auto start = std::chrono::steady_clock::now();
    auto answer = f();
    auto us = std::chrono::duration_cast<std::chrono::microseconds>(
                  std::chrono::steady_clock::now() - start).count();
    std::cout << label << ": " << answer << "  (" << us / 1000.0 << " ms)\n";
}

}  // namespace aoc
