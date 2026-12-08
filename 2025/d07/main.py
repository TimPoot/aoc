import sys

def part1(puzzle_input: str):
    coords_splitters = []
    x_coords_alive_beams = set()
    nr_lines = 0

    with open(puzzle_input, "r") as in_file:
        for y, line in enumerate(in_file):
            for x, char in enumerate(line):
                if char == "S":
                    x_coords_alive_beams.add(x)
                elif char == "^":
                    coords_splitters.append((x, y)) # Automatically sorts top to bottom
            
            nr_lines = y

    split_counter = 0
    for row in range(nr_lines + 1):
        relevant_splitters_in_row = [splitter for splitter in coords_splitters if splitter[1] == row and splitter[0] in x_coords_alive_beams]
        for relevant_splitter in relevant_splitters_in_row:
            split_counter += 1
            x_coords_alive_beams.remove(relevant_splitter[0])
            x_coords_alive_beams.add(relevant_splitter[0] + 1)
            x_coords_alive_beams.add(relevant_splitter[0] - 1)

    return split_counter

def part2(puzzle_input: str):
    with open(puzzle_input, "r") as in_file:
        return "TODO"

if __name__ == "__main__":
    puzzle_input = sys.argv[1]
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
