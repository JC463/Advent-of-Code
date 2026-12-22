from pathlib import Path
grid = []
input_path = Path(__file__).with_name("day3input.txt")

#Split into an arry
with input_path.open() as file:
    lines = [line.strip() for line in file]
    for line in lines:
        l = list(line)
        grid.append(l)

#Count squares
count = 0
maxCols = len(grid[0])
maxRows = len(grid)

#Check each item
for row in range(0,maxRows):
    for col in range(0,maxCols):
        if grid[row][col] == '#':
            #Check n by n square 
            maxSize = min(maxCols-col-1,maxRows-row-1) + 1
            if maxSize >= 2:
                for size in range(1,maxSize):
                    if grid[row][col+size] == '#' and grid[row+size][col] == '#' and grid[row+size][col+size] == '#':
                        count += 1

print(count)