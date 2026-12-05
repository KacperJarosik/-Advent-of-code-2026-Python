import re
from collections import deque
from itertools import product
from pathlib import Path


class Microwave:
    def __init__(self, number: int = 0):
        self.number = number

    def add(self, a: int) -> int:
        self.number = self.number * 10 + a
        return self.number

    def multiply(self, a: int) -> int:
        self.number = self.number * a
        return self.number

    def divide(self, a: int) -> int:
        self.number = self.number // a
        return self.number

    def change_digits(self, a: int, b: int) -> int:
        self.number = int(str(self.number).replace(str(a), str(b)))
        return self.number

    def oct(self) -> int:
        self.number = int(oct(self.number)[2:])
        return self.number

    def bksp(self) -> int:
        self.number = self.number // 10
        return self.number


def read_input(file_path: str | Path = "input.txt") -> list[str]:
    """Read button/command tokens from a text file and map them to function calls."""
    content = Path(file_path).read_text(encoding="utf-8")
    tokens = re.findall(r"\[([^\[\]]+)\]", content)

    instructions: list[str] = []
    for raw_token in tokens:
        token = raw_token.strip()

        if token == "bksp":
            instructions.append("bksp()")
        elif token == "oct":
            instructions.append("oct()")
        elif match := re.fullmatch(r"(-?\d+)\s*->\s*(-?\d+)", token):
            src_digit, dst_digit = match.groups()
            instructions.append(f"change_digits({src_digit},{dst_digit})")
        elif match := re.fullmatch(r"\*\s*(-?\d+(?:\.\d+)?)", token):
            instructions.append(f"multiply({match.group(1)})")
        elif match := re.fullmatch(r"/\s*(-?\d+(?:\.\d+)?)", token):
            instructions.append(f"divide({match.group(1)})")
        elif match := re.fullmatch(r"\+\s*(-?\d+(?:\.\d+)?)", token):
            instructions.append(f"add({match.group(1)})")
        elif match := re.fullmatch(r"(-?\d+(?:\.\d+)?)", token):
            instructions.append(f"add({match.group(1)})")
        else:
            raise ValueError(f"Unsupported instruction token: [{raw_token}]")

    return instructions


def part1() -> int:
    outputs = set()
    options = read_input("input.txt")

    for ops in product(options, repeat=3):
        microwave = Microwave()
        for op in ops:
            eval(f"microwave.{op}")
        outputs.add(microwave.number)
    return sum(outputs)


def part2() -> int:
    outputs = set()
    visited = set()
    queue = deque([0])
    options = read_input("input.txt")

    while queue:
        num = queue.popleft()
        if num >= 10000 or num in visited:
            continue
        visited.add(num)
        outputs.add(num)

        for op in options:
            m = Microwave(num)
            eval(f"m.{op}")
            if 0 <= m.number < 10000 and m.number not in visited:
                queue.append(m.number)

    return sum(outputs)



if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")