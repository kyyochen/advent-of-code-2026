import sys
from math import sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from aoc import read_input, run

"""
--- Day 3: Foggy Forest ---
The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.

The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.

That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.

For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#


This map contains 30 squares:

#####
#####
#####
#####
#####
Analyze your map of all the trees in the area. How many squares does the map contain?
"""

def create_grid(data: str) -> list[list[str]]:
    grid = []
    current_row = []
    for char in data:
        if char == '\n':
            grid.append(current_row)
            current_row = []
        else:
            current_row.append(char)
    grid.append(current_row)
    return grid

def get_square_count_helper(r: int, c: int, grid: list[list[str]]) -> int:
    # if start is at (r, c) then at each point diagonal is just (r + dr, c + dc)
    # expand right and down continuously
    rows = len(grid)
    cols = len(grid[0])
    squares_found = 0
    i = 1
    while r + i < rows and c + i < cols:
        if grid[r + i][c + i] == '#' and grid[r + i][c] == '#' and grid[r][c + i] == '#':
            squares_found += 1
        i += 1

    return squares_found

def part1(data: str):
    square_count = 0
    grid = create_grid(data)
    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#': 
                square_count += get_square_count_helper(r, c, grid)
    
    return square_count

"""
--- Part Two ---
As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....

These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#
This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######
Analyze your map again. Allowing for rotated squares, how many squares does the map contain?
"""

# do not think I actually need this lol 
# def valid_square(p1: tuple, p2: tuple, p3: tuple, p4: tuple) -> bool:
#     # for a square, get distance from all points to each other, mark it down

#     arr = []
#     arr.append(add_two_points(p1, p2))
#     arr.append(add_two_points(p1, p3))
#     arr.append(add_two_points(p1, p4))
#     arr.append(add_two_points(p2, p3))
#     arr.append(add_two_points(p2, p4))
#     arr.append(add_two_points(p3, p4))
#     arr.sort()

#     return arr[0] == arr[1] == arr[2] == arr[3] and arr[0] != 0

# def add_two_points(p1: tuple, p2: tuple) -> float:
#     x1, y1 = p1[0], p1[1]
#     x2, y2 = p2[0], p2[1]

#     return sqrt(abs(x2 - x1) ** 2 + abs(y2 - y1) ** 2)

def get_rotated_square_count_helper(r: int, c: int, grid: list[list[str]]) -> int:
    rows = len(grid)
    cols = len(grid[0])
    rotated_square_count = 0
    def valid(r: int, c: int) -> bool:
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] == '#'
    
    # we start at (r, c), we want to scan for the next most point, which could be anywhere below/right of us
    for row in range(r, rows):
        for col in range(c, cols):
            if (row, col) == (r, c):
                continue

            # if we are here then we have candidate, check to see if we have valid square
            if grid[row][col] == '#':
                dr, dc = row - r, col - c
                # swap dr and dc to get the other two things
                if valid(row + dc, col - dr) and valid(r + dc, c - dr):
                    rotated_square_count += 1


    return rotated_square_count

def part2(data: str):
    grid = create_grid(data)
    rows = len(grid)
    cols = len(grid)
    rotated_square_count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                rotated_square_count += get_rotated_square_count_helper(r, c, grid)

    return rotated_square_count



if __name__ == "__main__":
    data = read_input(3)
    run("Part 1", part1, data)
    run("Part 2", part2, data)
