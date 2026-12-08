import sys

ROYGBV = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def part1(puzzle_input: str):
    curr = "r"
    total_distance = 0

    with open(puzzle_input, "r") as in_file:
        program = list(in_file.read())
        for step in program:
            if ROYGBV[curr] < ROYGBV [step]:
                total_distance += ROYGBV[step] - ROYGBV[curr]
            else:
                total_distance += (5 - ROYGBV[curr]) + ROYGBV[step] + 1

            curr = step

    return total_distance

def part2(puzzle_input: str):
    curr = "r"
    total_distance = 0

    with open(puzzle_input, "r") as in_file:
        program = list(in_file.read())
        program.sort(key=lambda x: ROYGBV[x] if x != "r" else 6, reverse=True)
        print(program)

        for step in program:
            if ROYGBV[curr] < ROYGBV [step]:
                total_distance += ROYGBV[step] - ROYGBV[curr]
            else:
                total_distance += (5 - ROYGBV[curr]) + ROYGBV[step] + 1

            curr = step

    return total_distance

if __name__ == "__main__":
    puzzle_input = sys.argv[1]
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
