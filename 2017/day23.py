"""Day 23 of Advent of Code"""
import sys


def count_multiplications(instructions):
    """Execute the program and count executed mul instructions."""
    registers = dict.fromkeys("abcdefgh", 0)
    mul_counter = 0
    line_index = 0

    def value(operand):
        return registers[operand] if operand in registers else int(operand)

    while 0 <= line_index < len(instructions):
        command, x, y = instructions[line_index]

        if command == "set":
            registers[x] = value(y)
        elif command == "sub":
            registers[x] -= value(y)
        elif command == "mul":
            registers[x] *= value(y)
            mul_counter += 1
        elif command == "jnz":
            if value(x) != 0:
                line_index += value(y)
                continue
        else:
            raise ValueError(f"Unknown instruction: {command}")

        line_index += 1

    return mul_counter


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Aufruf: python3 day23.py <dateipfad>")

    with open(sys.argv[1], encoding="utf-8") as file:
        program = [line.split() for line in file if line.strip()]

    print(count_multiplications(program))
