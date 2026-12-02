from collections import Counter


def read_input(filename: str = "input.txt") -> list[int]:
    try:
        with open(filename, "r") as f:
            return [int(line) for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Ensure the file exists.")
        raise


def part1() -> int:
    most_common_numbers = [n for n, _ in Counter(read_input()).most_common(3)]
    return most_common_numbers[0] * most_common_numbers[1] * most_common_numbers[2]


def part2() -> int:
    counts = sorted(Counter(read_input()).items(), key=lambda item: item[1])
    rarest_numbers = [number for number, _ in counts[:3]]
    if len(rarest_numbers) < 3:
        raise ValueError("At least three distinct numbers are required.")
    return rarest_numbers[0] * rarest_numbers[1] * rarest_numbers[2]


if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")
