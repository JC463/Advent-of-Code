from pathlib import Path
input_path = Path(__file__).with_name("day11input.txt")
acc = 2026
with input_path.open() as file:
    lines = [line.strip() for line in file]
    for line in range((len(lines)-1),-1,-1):
        if "if" in line:
            codeString = line + " else acc"
        else:
            codeString = line
        exec(codeString)

print(acc)