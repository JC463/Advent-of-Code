from pathlib import Path
input_path = Path(__file__).with_name("day6input.txt")
connections = {}

with input_path.open() as file:
    lines = [line.strip() for line in file]
    for line in lines:
        start_text, rest = line.split("-", 1)
        firstNum = int(start_text)
        numbers = [int(n) for n in rest.split(",")]
        for num in numbers:
            connections.setdefault(firstNum, set()).add(num)
            connections.setdefault(num, set()).add(firstNum)

while len(connections) > 1:
    toRemove = [
        node for node, neighbors in connections.items()
        if len(neighbors) < 4
    ]

    if not toRemove:
        break

    for node in toRemove:
        neighbors = connections.pop(node)
        for neighbor in neighbors:
            if neighbor in connections:
                connections[neighbor].remove(node)


print(connections)