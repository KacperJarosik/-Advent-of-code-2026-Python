def find_smallest_period(s: str) -> int:
    n = len(s)
    for k in range(1, n + 1):
        is_valid = True
        for offset in range(k):
            chars = {s[i] for i in range(offset, n, k) if s[i] != "?"}
            if len(chars) > 1:
                is_valid = False
                break
        if is_valid:
            return k
    return n


def part1() -> int:
    def read_input(filename: str = "input.txt") -> list[list[str]]:
        try:
            with open(filename, "r") as f:
                return [list(line) for line in f.read().splitlines()]
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found. Ensure the file exists.")
            raise

    instructions = read_input()
    total_length = 0
    for instruction in instructions:
        total_length += find_smallest_period(instruction)
    return total_length
    

def part2() -> int:
    def read_input(filename: str = "input.txt") -> list[str]:
        try:
            with open(filename, "r") as f:
                return list("".join(f.read().split()))
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found. Ensure the file exists.")
            raise

    instruction = read_input()
    total_length = find_smallest_period(instruction)
    return total_length


if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")