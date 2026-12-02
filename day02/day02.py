def read_input(filename: str = "input.txt") -> str:
    try:
        with open(filename, "r") as f:
            return f.readline().strip()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Ensure the file exists.")
        raise


def part1() -> int:
    PATH = "roygbv"
    PROGRAM = read_input()
    current_position = 0
    distance = 0

    for c in PROGRAM:
        if c not in PATH:
            continue

        current_position = (current_position + 1) % len(PATH)
        distance += 1

        while PATH[current_position] != c:
            current_position = (current_position + 1) % len(PATH)
            distance += 1

    return distance


def part2() -> int:
    PATH = "roygbv"
    ORDER = "rvbgyo"
    PROGRAM = sorted(read_input(),key=lambda c: ORDER.index(c))
    current_position = 0
    distance = 0

    for c in PROGRAM:
        if c not in PATH:
            continue

        current_position = (current_position + 1) % len(PATH)
        distance += 1

        while PATH[current_position] != c:
            current_position = (current_position + 1) % len(PATH)
            distance += 1

    return distance


if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")