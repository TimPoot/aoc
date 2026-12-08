import os, sys

def part1(puzzle_input: str):
    with open(puzzle_input, "r") as in_file:
        return "TODO"

def part2(puzzle_input: str):
    with open(puzzle_input, "r") as in_file:
        return "TODO"

if __name__ == "__main__":
    input_flag = sys.argv[1]

    if input_flag == "--example":
        puzzle_input = os.path.join(os.path.dirname(os.path.abspath(__file__)), "example.txt" if input_flag == "--example" else "in.txt")
    elif input_flag == "--in":
        puzzle_input = os.path.join(os.path.dirname(os.path.abspath(__file__)), "example.txt" if input_flag == "--example" else "in.txt")
    else:
        print("INVALID INPUT")
        sys.exit(1)
    
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
