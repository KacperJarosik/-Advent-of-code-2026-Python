def read_input(filename: str = "input.txt") -> list[list[str]]:
    try:
        with open(filename, "r") as f:
            return [list(line) for line in f.read().splitlines()]
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Ensure the file exists.")
        raise


def part1() -> int:
    map = read_input()
    squares_number = 0

    for r1 in range(len(map)):
        for c1 in range(len(map[0])):
            if map[r1][c1] == "#":
                for c2 in range(c1+1,len(map[0])):
                    if map[r1][c2] == "#":
                        r2 = r1 + (c2 - c1)
                        if r2 < len(map) and map[r2][c1] == "#" and map[r2][c2] == "#":
                            squares_number += 1
                            
    return squares_number


def part2() -> int:
    grid = read_input()
    points = {
            (r, c)
            for r, row in enumerate(grid)
            for c, cell in enumerate(row)
            if cell == "#"
        }
    squares: set[tuple[tuple[int, int], ...]] = set()

    for r1, c1 in points:
        for r2, c2 in points:
            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1
            corner3 = (r2 + dc, c2 - dr)
            corner4 = (r1 + dc, c1 - dr)
            if corner3 in points and corner4 in points:
                squares.add(tuple(sorted(((r1, c1), (r2, c2), corner3, corner4))))
    
    return len(squares)


if __name__ == "__main__":
    print(f"Result part1: {part1()}")
    print(f"Result part2: {part2()}")