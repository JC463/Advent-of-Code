from collections import deque
from heapq import heappop, heappush
from pathlib import Path

input_path = Path(__file__).with_name("day10input.txt")
moves = (("L", 0, -1), ("D", 1, 0), ("R", 0, 1), ("U", -1, 0))


def search(sec):
    rows = len(sec)
    cols = len(sec[0])
    starts = tuple(
        sorted(
            (row, col)
            for row in range(rows)
            for col in range(cols)
            if sec[row][col] == "@"
        )
    )
    goals = [
        (row, col)
        for row in range(rows)
        for col in range(cols)
        if sec[row][col] == "S"
    ]

    if not starts:
        raise ValueError("Region contains no @")
    if not goals:
        raise ValueError("Region contains no S")

    distances = [[None] * cols for _ in range(rows)]
    queue = deque()
    for row, col in goals:
        distances[row][col] = 0
        queue.append((row, col))

    while queue:
        row, col = queue.popleft()
        for _, rowStep, colStep in moves:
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

    if any(distances[row][col] is None for row, col in starts):
        raise ValueError("At least one @ cannot reach any S")

    def heuristic(state):
        return max(distances[row][col] for row, col in state)

    frontier = [(heuristic(starts), 0, starts)]
    bestDistance = {starts: 0}
    previous = {}
    goals = set(goals)

    while frontier:
        _, distance, state = heappop(frontier)
        if distance != bestDistance[state]:
            continue

        if all(position in goals for position in state):
            path = []
            while state != starts:
                state, move = previous[state]
                path.append(move)
            return "".join(reversed(path))

        for move, rowStep, colStep in moves:
            nextState = []
            for row, col in state:
                nextRow = row + rowStep
                nextCol = col + colStep
                if (
                    not (0 <= nextRow < rows and 0 <= nextCol < cols)
                    or sec[nextRow][nextCol] == "#"
                ):
                    nextRow, nextCol = row, col
                nextState.append((nextRow, nextCol))

            nextState = tuple(sorted(nextState))
            nextDistance = distance + 1
            if nextDistance < bestDistance.get(nextState, float("inf")):
                bestDistance[nextState] = nextDistance
                previous[nextState] = (state, move)
                heappush(
                    frontier,
                    (nextDistance + heuristic(nextState), nextDistance, nextState),
                )

    raise ValueError("No broadcast instruction sequence reaches all S tiles")


with input_path.open() as file:
    sections = [
        [list(line) for line in section.splitlines()]
        for section in file.read().strip().split("\n\n")
    ]

total = 1
for sectionNumber, section in enumerate(sections, start=1):
    instructions = search(section)
    print(f"Region {sectionNumber}: {len(instructions)} ({instructions})")
    total *= len(instructions)

print(total)
