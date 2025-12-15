import sys

def part1(puzzle_input: str):
    total_joltage = 0

    with open(puzzle_input, "r") as in_file:
        for line in in_file:
            batteries = [int(value) for value in line if value != "\n"]

            for joltage in range(9, 0, -1):
                try:
                    joltage_idx = batteries.index(joltage)
                except:
                    continue

                batteries_left = batteries[joltage_idx + 1:]
                if batteries_left == []:
                    continue

                max_joltage = int(str(joltage) + str(max(batteries_left)))
                total_joltage += max_joltage
                break

    return total_joltage

def part2(puzzle_input: str):
    total_joltage = 0

    with open(puzzle_input, "r") as in_file:
        for line in in_file:
            batteries = [int(value) for value in line if value != "\n"]
            batteries_to_check = batteries

            batteries_required = 12
            current_joltage = ""
            while batteries_required > 0:
                for joltage in range(9, 0, -1):
                    # print(f"Check joltage {joltage}")
                    try:
                        joltage_idx = batteries_to_check.index(joltage)
                    except:
                        # print(f"Could not find joltage, moving on to next")
                        continue

                    batteries_left = batteries_to_check[joltage_idx + 1:]
                    if len(batteries_left) < batteries_required - 1:
                        # print(f"Not enough batteries left after batty, moving on to next")
                        continue

                    current_joltage += str(joltage)
                    batteries_required -= 1
                    batteries_to_check = batteries_left
                    # print(f"Found qualifiyng battery! New current joltage: {current_joltage} - Batteries required: {batteries_required} - Batteries to check: {batteries_to_check}")
                    break

            # print(f"For line: {line[:-1]} found joltage: {current_joltage}")
            total_joltage += int(current_joltage)

    return total_joltage

if __name__ == "__main__":
    puzzle_input = sys.argv[1]
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
