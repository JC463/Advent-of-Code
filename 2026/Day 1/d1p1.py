from pathlib import Path

numbers = {}
input_path = Path(__file__).with_name("day1input.txt")

with input_path.open() as file:
    for line in file:
        if line.strip():
            num = int(line)
            numbers[num] = numbers.get(num, 0) + 1

result = 1
for i in range(0,3):
    t = max(numbers, key=numbers.get)
    result *= t
    del numbers[t]

print(result)