from collections import deque


reachable = {0}
to_check = deque([0])

while to_check:
    n = to_check.popleft()
    digits = str(n)
    next_values = [
        n // 3,
        int(digits.replace("1", "9")),
        int(digits + "1"),
        n * 5,
        int(digits + "6"),
        n // 10,
        int(digits.replace("0", "8")),
        int(oct(n)[2:]),
        n * 7,
    ]

    for value in next_values:
        if value > 9999:
            value = n
        if value not in reachable:
            reachable.add(value)
            to_check.append(value)

print(sum(reachable))
