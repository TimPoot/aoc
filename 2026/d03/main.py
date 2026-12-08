import sys

def part1(puzzle_input: str):
    tree_set = set()
    total_squarees = 0

    with open(puzzle_input, "r") as in_file:
        line_length = 0

        for y, line in enumerate(in_file):
            for x, char in enumerate(line):
                if char == "#":
                    tree_set.add((x, y))

            line_length = len(line)

        curr_distance = -1

        for tree in tree_set:
            for i in range(tree[0] + 1, line_length):
                if (i, tree[1]) not in tree_set:
                    continue

                curr_distance = i - tree[0]

                if (tree[0] + curr_distance, tree[1] + curr_distance) not in tree_set:
                    continue

                if (tree[0], tree[1] + curr_distance) not in tree_set:
                    continue

                total_squarees += 1

        return total_squarees

def part2(puzzle_input: str):
    tree_set = set()
    total_squarees = 0

    with open(puzzle_input, "r") as in_file:
        for y, line in enumerate(in_file):
            for x, char in enumerate(line):
                if char == "#":
                    tree_set.add((x, y))

        curr_step = (0, 0)

        for tree_a in tree_set:
            print(f"Current tree_a: {tree_a}")
            for tree_b in tree_set:
                #skip all posible counterclockwise headaches
                if tree_b == tree_a or tree_b[1] < tree_a[1] or (tree_b[0] < tree_a[0] and tree_b[1] == tree_a[1]):
                    continue

                curr_step = (tree_b[0] - tree_a[0], tree_b[1] - tree_a[1])
                if (tree_b[0] - curr_step[1], tree_b[1] + curr_step[0]) not in tree_set:
                    continue

                if ((tree_b[0] - curr_step[1]) - curr_step[0], (tree_b[1] + curr_step[0]) - curr_step[1]) not in tree_set:
                    continue

                print(f"FOUND! with tree_b: {tree_b}")
                total_squarees += 1

    return total_squarees / 2

if __name__ == "__main__":
    puzzle_input = sys.argv[1]
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
