from collections import deque
from pathlib import Path

input_path = Path(__file__).with_name("day10input.txt")
total = 1

def search(sec):
    totalSum = 0
    rows = len(sec)
    cols = len(sec[0])
    distances = [[None] * cols for _ in range(rows)]
    queue = deque()

    for row in range(rows):
        for col in range(cols):
            if sec[row][col] == "S":
                distances[row][col] = 0
                queue.append((row, col))

    if not queue:
        raise ValueError("Maze section contains no S")

    while queue:
        row, col = queue.popleft()
        for rowStep, colStep in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nextRow = row + rowStep
            nextCol = col + colStep
            if (
                0 <= nextRow < rows
                and 0 <= nextCol < cols
                and sec[nextRow][nextCol] != "#"
                and distances[nextRow][nextCol] is None
            ):
                distances[nextRow][nextCol] = distances[row][col] + 1
                queue.append((nextRow, nextCol))

    for row in range(rows):
        for col in range(cols):
            if sec[row][col] == "@":
                distance = distances[row][col]
                if distance is None:
                    raise ValueError(f"No path from start at ({row}, {col}) to any S")
                totalSum += distance

    return totalSum

with input_path.open() as file:
    sections = [
        [list(line) for line in section.splitlines()]
        for section in file.read().strip().split("\n\n")
    ]

for section in sections:
    total *= search(section)

print(total)