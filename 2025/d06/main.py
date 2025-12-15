import sys
import re
import math

def part1(puzzle_input: str):
    problems = []
    number_regex = r"(\d+|[\+\*])"

    with open(puzzle_input, "r") as in_file:
        for line in in_file:
            for i, element in enumerate(re.findall(number_regex, line)):
                if element == "" or element == "\n":
                    continue

                if len(problems) <= i:
                    problems.append([element])
                else:
                    problems[i].append(element)

    grand_total = 0
    for problem in problems:
        mult = problem[-1] == "*"
        problem_numbers = [int(x) for x in problem[:-1]]

        if mult:
            grand_total += math.prod(problem_numbers)
        else:
            grand_total += sum(problem_numbers)

    return grand_total

def part2(puzzle_input: str):
    numbers = []
    operators = []
    operator_regex = r"([\+\*])"
    nr_numbers = 0
    
    grand_total = 0

    with open(puzzle_input, "r") as in_file:
        lines = in_file.read().split("\n")
        nr_numbers = len(lines) - 1

        for i in range(len(lines[0])):
            current_number = lines[0][i]
            for j in range(1, nr_numbers):
                current_number += lines[j][i]

            numbers.append(current_number)

        operators = re.findall(operator_regex, lines[-1])

    empty_string = " " * nr_numbers 
    filtered_converted_numbers = list(map(lambda x: int(x), filter(lambda x: x != empty_string, numbers)))

    for i, operator in enumerate(operators):
        l_bound = nr_numbers * i
        if operator == "*":
            grand_total += math.prod(filtered_converted_numbers[l_bound : l_bound + nr_numbers])
        else:
            grand_total += sum(filtered_converted_numbers[l_bound : l_bound + nr_numbers])

    return grand_total

if __name__ == "__main__":
    puzzle_input = sys.argv[1]
    print(f"Solution p1: {part1(puzzle_input)}")
    print(f"Solution p2: {part2(puzzle_input)}")
