#This is an awful program that I just left for ages 
from pathlib import Path
input_path = Path(__file__).with_name("day11input.txt")
options = {2026}
with input_path.open() as file:
    lines = [line.strip() for line in file]
    for line in range((len(lines)-1),-1,-1):
        print(line, " and ", len(options))
        for acc in options.copy():
            if "if" in lines[line]:
                operation, condition = lines[line].split(" if ", 1)
                operation = operation.replace("+", "-",1)
                if (eval(condition)):
                    options.remove(acc)
                exec(operation)
                if (eval(condition)):
                    options.add(acc)
            else:
                operation = lines[line]
                operation = operation.replace("+", "-",1)
                options.remove(acc)
                exec(operation)
                options.add(acc)

print(len(options))